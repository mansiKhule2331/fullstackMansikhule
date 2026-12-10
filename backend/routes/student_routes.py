"""Student profile routes."""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from db import students_col, users_col
from middleware.auth_middleware import role_required
from utils.validators import is_valid_cgpa, is_valid_percentage
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

student_routes = Blueprint("student_routes", __name__)


@student_routes.route("", methods=["GET"])
@jwt_required()
@role_required("admin", "recruiter")
def list_students():
    """Admin/recruiter: list all students (for browsing candidates)."""
    students = list(students_col.find())
    enriched = []
    for s in students:
        user = users_col.find_one({"_id": s["user_id"]})
        s["name"] = user["name"] if user else ""
        s["email"] = user["email"] if user else ""
        enriched.append(s)
    return success("Students fetched.", serialize_doc(enriched))


@student_routes.route("/me", methods=["GET"])
@jwt_required()
@role_required("student")
def get_my_student_profile():
    """Return the student profile document for the currently logged-in user."""
    current_user_id = get_jwt_identity()
    student = students_col.find_one({"user_id": to_object_id(current_user_id)})
    if not student:
        return error("Student profile not found.", status=404)
    user = users_col.find_one({"_id": student["user_id"]})
    result = serialize_doc(student)
    result["name"] = user["name"] if user else ""
    result["email"] = user["email"] if user else ""
    return success("Student profile fetched.", result)


@student_routes.route("/<student_id>", methods=["GET"])
@jwt_required()
def get_student(student_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    student = students_col.find_one({"_id": to_object_id(student_id)})
    if not student:
        return error("Student not found.", status=404)

    # Students may only view their own profile; recruiters/admin may view any.
    if claims.get("role") == "student" and str(student["user_id"]) != current_user_id:
        return error("Access denied.", status=403)

    user = users_col.find_one({"_id": student["user_id"]})
    result = serialize_doc(student)
    result["name"] = user["name"] if user else ""
    result["email"] = user["email"] if user else ""
    return success("Student fetched.", result)


@student_routes.route("/<student_id>", methods=["PUT"])
@jwt_required()
@role_required("student", "admin")
def update_student(student_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    student = students_col.find_one({"_id": to_object_id(student_id)})
    if not student:
        return error("Student not found.", status=404)

    if claims.get("role") == "student" and str(student["user_id"]) != current_user_id:
        return error("Access denied.", status=403)

    data = request.get_json(silent=True) or {}

    if "cgpa" in data and not is_valid_cgpa(data["cgpa"]):
        return error("CGPA must be between 0 and 10.")
    if "tenth_percentage" in data and not is_valid_percentage(data["tenth_percentage"]):
        return error("10th percentage must be between 0 and 100.")
    if "twelfth_percentage" in data and not is_valid_percentage(data["twelfth_percentage"]):
        return error("12th percentage must be between 0 and 100.")

    allowed_fields = [
        "roll_no", "course", "department", "academic_year", "cgpa",
        "tenth_percentage", "twelfth_percentage", "backlogs", "skills",
        "certifications", "projects", "experience", "phone", "address",
    ]
    update_doc = {k: v for k, v in data.items() if k in allowed_fields}
    update_doc["updated_at"] = now_utc()

    students_col.update_one({"_id": student["_id"]}, {"$set": update_doc})
    updated = students_col.find_one({"_id": student["_id"]})
    return success("Student profile updated.", serialize_doc(updated))
