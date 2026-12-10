"""Job posting routes."""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from db import jobs_col, companies_col, students_col
from middleware.auth_middleware import role_required
from services.eligibility_service import check_eligibility
from utils.validators import require_fields
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

job_routes = Blueprint("job_routes", __name__)


@job_routes.route("/mine", methods=["GET"])
@jwt_required()
@role_required("recruiter")
def list_my_jobs():
    """Recruiter: list all jobs posted by their own company, regardless of status."""
    current_user_id = get_jwt_identity()
    company = companies_col.find_one({"user_id": to_object_id(current_user_id)})
    if not company:
        return error("Company profile not found.", status=404)
    jobs = list(jobs_col.find({"company_id": company["_id"]}).sort("created_at", -1))
    return success("Your jobs fetched.", serialize_doc(jobs))


@job_routes.route("", methods=["GET"])
def list_jobs():
    """Public: list open jobs. Supports simple query filters."""
    query = {"status": {"$in": ["open", "active"]}}
    department = request.args.get("department")
    location = request.args.get("location")
    if department:
        query["eligible_departments"] = department
    if location:
        query["location"] = {"$regex": location, "$options": "i"}

    jobs = list(jobs_col.find(query).sort("created_at", -1))
    return success("Jobs fetched.", serialize_doc(jobs))


@job_routes.route("/<job_id>", methods=["GET"])
def get_job(job_id):
    job = jobs_col.find_one({"_id": to_object_id(job_id)})
    if not job:
        return error("Job not found.", status=404)
    company = companies_col.find_one({"_id": job.get("company_id")})
    result = serialize_doc(job)
    result["company"] = serialize_doc(company) if company else None
    return success("Job fetched.", result)


@job_routes.route("", methods=["POST"])
@jwt_required()
@role_required("recruiter")
def create_job():
    current_user_id = get_jwt_identity()
    company = companies_col.find_one({"user_id": to_object_id(current_user_id)})
    if not company:
        return error("Company profile not found.", status=404)
    if company.get("status") != "approved":
        return error("Your company must be approved by the admin before posting jobs.", status=403)

    data = request.get_json(silent=True) or {}
    missing = require_fields(data, ["title", "description", "deadline"])
    if missing:
        return error(f"Missing required fields: {', '.join(missing)}")
    if not data.get("required_skills"):
        return error("Required skills must be specified.")

    job_doc = {
        "company_id": company["_id"],
        "title": data["title"].strip(),
        "description": data["description"].strip(),
        "required_skills": data.get("required_skills", []),
        "minimum_cgpa": data.get("minimum_cgpa"),
        "minimum_tenth": data.get("minimum_tenth"),
        "minimum_twelfth": data.get("minimum_twelfth"),
        "backlog_allowed": data.get("backlog_allowed", 0),
        "eligible_departments": data.get("eligible_departments", []),
        "qualification": data.get("qualification", ""),
        "experience_required": data.get("experience_required", ""),
        "salary": data.get("salary", ""),
        "location": data.get("location", ""),
        "job_type": data.get("job_type", "Full-time"),
        "deadline": data["deadline"],
        "status": "pending",  # requires admin approval before going live
        "created_at": now_utc(),
    }
    job_id = jobs_col.insert_one(job_doc).inserted_id
    return success("Job created and submitted for admin approval.", {"job_id": str(job_id)}, status=201)


@job_routes.route("/<job_id>", methods=["PUT"])
@jwt_required()
@role_required("recruiter", "admin")
def update_job(job_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    job = jobs_col.find_one({"_id": to_object_id(job_id)})
    if not job:
        return error("Job not found.", status=404)

    if claims.get("role") == "recruiter":
        company = companies_col.find_one({"user_id": to_object_id(current_user_id)})
        if not company or job["company_id"] != company["_id"]:
            return error("Access denied.", status=403)

    data = request.get_json(silent=True) or {}
    allowed_fields = [
        "title", "description", "required_skills", "minimum_cgpa", "minimum_tenth",
        "minimum_twelfth", "backlog_allowed", "eligible_departments", "qualification",
        "experience_required", "salary", "location", "job_type", "deadline",
    ]
    if claims.get("role") == "admin":
        allowed_fields.append("status")  # admin can approve/reject/close

    update_doc = {k: v for k, v in data.items() if k in allowed_fields}
    jobs_col.update_one({"_id": job["_id"]}, {"$set": update_doc})
    updated = jobs_col.find_one({"_id": job["_id"]})
    return success("Job updated.", serialize_doc(updated))


@job_routes.route("/<job_id>", methods=["DELETE"])
@jwt_required()
@role_required("recruiter", "admin")
def delete_job(job_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    job = jobs_col.find_one({"_id": to_object_id(job_id)})
    if not job:
        return error("Job not found.", status=404)

    if claims.get("role") == "recruiter":
        company = companies_col.find_one({"user_id": to_object_id(current_user_id)})
        if not company or job["company_id"] != company["_id"]:
            return error("Access denied.", status=403)

    jobs_col.delete_one({"_id": job["_id"]})
    return success("Job deleted.")


@job_routes.route("/<job_id>/check-eligibility", methods=["POST"])
@jwt_required()
@role_required("student")
def check_job_eligibility(job_id):
    current_user_id = get_jwt_identity()
    student = students_col.find_one({"user_id": to_object_id(current_user_id)})
    if not student:
        return error("Student profile not found.", status=404)

    job = jobs_col.find_one({"_id": to_object_id(job_id)})
    if not job:
        return error("Job not found.", status=404)

    result = check_eligibility(student, job)
    return success("Eligibility checked.", result)
