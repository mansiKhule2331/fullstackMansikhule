"""Job application routes."""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from pymongo.errors import DuplicateKeyError

from db import applications_col, students_col, jobs_col, companies_col, resumes_col, users_col
from middleware.auth_middleware import role_required
from services.eligibility_service import check_eligibility
from services.notification_service import notify
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

application_routes = Blueprint("application_routes", __name__)

VALID_STATUSES = [
    "Applied", "Under Review", "Shortlisted", "Rejected",
    "Interview Scheduled", "Selected", "Not Selected",
]


@application_routes.route("", methods=["POST"])
@jwt_required()
@role_required("student")
def apply_to_job():
    current_user_id = get_jwt_identity()
    student = students_col.find_one({"user_id": to_object_id(current_user_id)})
    if not student:
        return error("Student profile not found.", status=404)

    data = request.get_json(silent=True) or {}
    job_id = data.get("job_id")
    if not job_id:
        return error("job_id is required.")

    job = jobs_col.find_one({"_id": to_object_id(job_id)})
    if not job or job.get("status") not in ("open", "active"):
        return error("This job is not currently accepting applications.", status=404)

    eligibility = check_eligibility(student, job)
    if not eligibility["eligible"]:
        return error(f"You are not eligible for this job. {eligibility['reason']}", status=403)

    resume = resumes_col.find_one({"student_id": student["_id"]}, sort=[("uploaded_at", -1)])

    app_doc = {
        "student_id": student["_id"],
        "job_id": job["_id"],
        "resume_id": resume["_id"] if resume else None,
        "eligibility_status": "Eligible",
        "eligibility_reason": eligibility["reason"],
        "application_date": now_utc(),
        "status": "Applied",
        "created_at": now_utc(),
        "updated_at": now_utc(),
    }
    try:
        app_id = applications_col.insert_one(app_doc).inserted_id
    except DuplicateKeyError:
        return error("You have already applied to this job.", status=409)

    # Notify the recruiter
    company = companies_col.find_one({"_id": job["company_id"]})
    if company:
        recruiter_user = users_col.find_one({"_id": company["user_id"]})
        if recruiter_user:
            notify(
                recruiter_user["_id"],
                "New Application Received",
                f"A new application was submitted for '{job['title']}'.",
                category="application_submitted",
                email=recruiter_user.get("email"),
            )

    return success("Application submitted successfully.", {"application_id": str(app_id)}, status=201)


@application_routes.route("/student/<student_id>", methods=["GET"])
@jwt_required()
def get_student_applications(student_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    student = students_col.find_one({"_id": to_object_id(student_id)})
    if not student:
        return error("Student not found.", status=404)
    if claims.get("role") == "student" and str(student["user_id"]) != current_user_id:
        return error("Access denied.", status=403)

    applications = list(applications_col.find({"student_id": student["_id"]}).sort("created_at", -1))
    enriched = []
    for app in applications:
        job = jobs_col.find_one({"_id": app["job_id"]})
        company = companies_col.find_one({"_id": job["company_id"]}) if job else None
        item = serialize_doc(app)
        item["job_title"] = job.get("title") if job else "Unknown"
        item["company_name"] = company.get("company_name") if company else "Unknown"
        enriched.append(item)
    return success("Applications fetched.", enriched)


@application_routes.route("/job/<job_id>", methods=["GET"])
@jwt_required()
@role_required("recruiter", "admin")
def get_job_applications(job_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    job = jobs_col.find_one({"_id": to_object_id(job_id)})
    if not job:
        return error("Job not found.", status=404)

    if claims.get("role") == "recruiter":
        company = companies_col.find_one({"user_id": to_object_id(current_user_id)})
        if not company or job["company_id"] != company["_id"]:
            return error("Access denied.", status=403)

    applications = list(applications_col.find({"job_id": job["_id"]}).sort("created_at", -1))
    enriched = []
    for app in applications:
        student = students_col.find_one({"_id": app["student_id"]})
        user = users_col.find_one({"_id": student["user_id"]}) if student else None
        item = serialize_doc(app)
        item["student_name"] = user.get("name") if user else "Unknown"
        item["student_email"] = user.get("email") if user else "Unknown"
        enriched.append(item)
    return success("Applications fetched.", enriched)


@application_routes.route("/<application_id>/status", methods=["PUT"])
@jwt_required()
@role_required("recruiter", "admin")
def update_application_status(application_id):
    data = request.get_json(silent=True) or {}
    new_status = data.get("status")
    if new_status not in VALID_STATUSES:
        return error(f"Invalid status. Must be one of: {', '.join(VALID_STATUSES)}")

    app = applications_col.find_one({"_id": to_object_id(application_id)})
    if not app:
        return error("Application not found.", status=404)

    applications_col.update_one(
        {"_id": app["_id"]},
        {"$set": {"status": new_status, "updated_at": now_utc()}},
    )

    student = students_col.find_one({"_id": app["student_id"]})
    job = jobs_col.find_one({"_id": app["job_id"]})
    if student and job:
        user = users_col.find_one({"_id": student["user_id"]})
        if user:
            category_map = {
                "Shortlisted": "shortlisted", "Rejected": "rejected",
                "Selected": "selected", "Interview Scheduled": "interview_scheduled",
            }
            notify(
                user["_id"],
                f"Application Status Updated: {new_status}",
                f"Your application for '{job['title']}' is now '{new_status}'.",
                category=category_map.get(new_status, "general"),
                email=user.get("email"),
            )

    return success("Application status updated.")
