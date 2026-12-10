"""Placement record routes."""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from db import placements_col, students_col, jobs_col, companies_col, users_col, applications_col
from middleware.auth_middleware import role_required
from services.notification_service import notify
from utils.validators import require_fields
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

placement_routes = Blueprint("placement_routes", __name__)


@placement_routes.route("", methods=["GET"])
@jwt_required()
def list_placements():
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    query = {}
    if claims.get("role") == "student":
        student = students_col.find_one({"user_id": to_object_id(current_user_id)})
        if not student:
            return error("Student profile not found.", status=404)
        query["student_id"] = student["_id"]
    elif claims.get("role") == "recruiter":
        company = companies_col.find_one({"user_id": to_object_id(current_user_id)})
        if not company:
            return error("Company profile not found.", status=404)
        query["company_id"] = company["_id"]
    # admin sees all

    placements = list(placements_col.find(query).sort("created_at", -1))
    enriched = []
    for p in placements:
        student = students_col.find_one({"_id": p["student_id"]})
        company = companies_col.find_one({"_id": p["company_id"]})
        job = jobs_col.find_one({"_id": p["job_id"]})
        user = users_col.find_one({"_id": student["user_id"]}) if student else None
        item = serialize_doc(p)
        item["student_name"] = user.get("name") if user else "Unknown"
        item["company_name"] = company.get("company_name") if company else "Unknown"
        item["job_title"] = job.get("title") if job else "Unknown"
        enriched.append(item)
    return success("Placements fetched.", enriched)


@placement_routes.route("", methods=["POST"])
@jwt_required()
@role_required("recruiter", "admin")
def create_placement():
    data = request.get_json(silent=True) or {}
    missing = require_fields(data, ["student_id", "job_id", "package"])
    if missing:
        return error(f"Missing required fields: {', '.join(missing)}")

    student = students_col.find_one({"_id": to_object_id(data["student_id"])})
    job = jobs_col.find_one({"_id": to_object_id(data["job_id"])})
    if not student or not job:
        return error("Student or job not found.", status=404)

    placement_doc = {
        "student_id": student["_id"],
        "company_id": job["company_id"],
        "job_id": job["_id"],
        "package": data["package"],
        "joining_date": data.get("joining_date", ""),
        "placement_year": data.get("placement_year", ""),
        "status": "Confirmed",
        "created_at": now_utc(),
    }
    placement_id = placements_col.insert_one(placement_doc).inserted_id

    # Update the related application to Selected, if present
    applications_col.update_many(
        {"student_id": student["_id"], "job_id": job["_id"]},
        {"$set": {"status": "Selected", "updated_at": now_utc()}},
    )

    user = users_col.find_one({"_id": student["user_id"]})
    if user:
        notify(
            user["_id"], "Placement Confirmed!",
            f"Congratulations! You have been placed at this company for '{job['title']}' "
            f"with package {data['package']}.",
            category="placement_confirmed", email=user.get("email"),
        )

    return success("Placement recorded.", {"placement_id": str(placement_id)}, status=201)


@placement_routes.route("/<placement_id>", methods=["PUT"])
@jwt_required()
@role_required("admin")
def update_placement(placement_id):
    placement = placements_col.find_one({"_id": to_object_id(placement_id)})
    if not placement:
        return error("Placement not found.", status=404)

    data = request.get_json(silent=True) or {}
    allowed_fields = ["package", "joining_date", "placement_year", "status"]
    update_doc = {k: v for k, v in data.items() if k in allowed_fields}
    placements_col.update_one({"_id": placement["_id"]}, {"$set": update_doc})
    updated = placements_col.find_one({"_id": placement["_id"]})
    return success("Placement updated.", serialize_doc(updated))
