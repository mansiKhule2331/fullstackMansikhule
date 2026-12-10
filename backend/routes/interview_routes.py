"""Human interview scheduling & result management routes."""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from db import interviews_col, students_col, jobs_col, companies_col, users_col, applications_col
from middleware.auth_middleware import role_required
from services.notification_service import notify
from utils.validators import require_fields
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

interview_routes = Blueprint("interview_routes", __name__)

VALID_MODES = ["Online", "Offline", "AI Interview"]
VALID_STATUSES = ["Scheduled", "Completed", "Cancelled", "Rescheduled"]


@interview_routes.route("", methods=["POST"])
@jwt_required()
@role_required("recruiter", "admin")
def schedule_interview():
    data = request.get_json(silent=True) or {}
    missing = require_fields(data, ["student_id", "job_id", "date", "time", "mode"])
    if missing:
        return error(f"Missing required fields: {', '.join(missing)}")

    if data["mode"] not in VALID_MODES:
        return error(f"Mode must be one of: {', '.join(VALID_MODES)}")

    student = students_col.find_one({"_id": to_object_id(data["student_id"])})
    job = jobs_col.find_one({"_id": to_object_id(data["job_id"])})
    if not student or not job:
        return error("Student or job not found.", status=404)

    interview_doc = {
        "student_id": student["_id"],
        "job_id": job["_id"],
        "application_id": to_object_id(data.get("application_id")) if data.get("application_id") else None,
        "date": data["date"],
        "time": data["time"],
        "mode": data["mode"],
        "round": data.get("round", "Round 1"),
        "location_or_link": data.get("location_or_link", ""),
        "status": "Scheduled",
        "result": None,
        "feedback": "",
        "created_at": now_utc(),
        "updated_at": now_utc(),
    }
    interview_id = interviews_col.insert_one(interview_doc).inserted_id

    if data.get("application_id"):
        applications_col.update_one(
            {"_id": to_object_id(data["application_id"])},
            {"$set": {"status": "Interview Scheduled", "updated_at": now_utc()}},
        )

    user = users_col.find_one({"_id": student["user_id"]})
    if user:
        notify(
            user["_id"], "Interview Scheduled",
            f"Your interview for '{job['title']}' is scheduled on {data['date']} at {data['time']} ({data['mode']}).",
            category="interview_scheduled", email=user.get("email"),
        )

    return success("Interview scheduled.", {"interview_id": str(interview_id)}, status=201)


@interview_routes.route("/student/<student_id>", methods=["GET"])
@jwt_required()
def get_student_interviews(student_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()
    student = students_col.find_one({"_id": to_object_id(student_id)})
    if not student:
        return error("Student not found.", status=404)
    if claims.get("role") == "student" and str(student["user_id"]) != current_user_id:
        return error("Access denied.", status=403)

    interviews = list(interviews_col.find({"student_id": student["_id"]}).sort("created_at", -1))
    enriched = []
    for iv in interviews:
        job = jobs_col.find_one({"_id": iv["job_id"]})
        item = serialize_doc(iv)
        item["job_title"] = job.get("title") if job else "Unknown"
        enriched.append(item)
    return success("Interviews fetched.", enriched)


@interview_routes.route("/job/<job_id>", methods=["GET"])
@jwt_required()
@role_required("recruiter", "admin")
def get_job_interviews(job_id):
    interviews = list(interviews_col.find({"job_id": to_object_id(job_id)}).sort("created_at", -1))
    return success("Interviews fetched.", serialize_doc(interviews))


@interview_routes.route("/<interview_id>", methods=["PUT"])
@jwt_required()
@role_required("recruiter", "admin")
def update_interview(interview_id):
    interview = interviews_col.find_one({"_id": to_object_id(interview_id)})
    if not interview:
        return error("Interview not found.", status=404)

    data = request.get_json(silent=True) or {}
    allowed_fields = ["date", "time", "mode", "round", "location_or_link", "status", "result", "feedback"]
    if "status" in data and data["status"] not in VALID_STATUSES:
        return error(f"Status must be one of: {', '.join(VALID_STATUSES)}")

    update_doc = {k: v for k, v in data.items() if k in allowed_fields}
    update_doc["updated_at"] = now_utc()
    interviews_col.update_one({"_id": interview["_id"]}, {"$set": update_doc})

    student = students_col.find_one({"_id": interview["student_id"]})
    if student:
        user = users_col.find_one({"_id": student["user_id"]})
        if user:
            notify(
                user["_id"], "Interview Updated",
                "Your interview details/result have been updated. Please check your dashboard.",
                category="interview_updated", email=user.get("email"),
            )

    updated = interviews_col.find_one({"_id": interview["_id"]})
    return success("Interview updated.", serialize_doc(updated))
