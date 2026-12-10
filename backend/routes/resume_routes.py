"""Resume upload, parsing, and analysis routes."""
import os
import uuid
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.utils import secure_filename

from config import Config
from db import students_col, resumes_col, resume_analysis_col, jobs_col
from middleware.auth_middleware import role_required
from services.resume_parser import parse_resume
from services.resume_screening import screen_resume
from utils.validators import allowed_file
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

resume_routes = Blueprint("resume_routes", __name__)


@resume_routes.route("/upload", methods=["POST"])
@jwt_required()
@role_required("student")
def upload_resume():
    current_user_id = get_jwt_identity()
    student = students_col.find_one({"user_id": to_object_id(current_user_id)})
    if not student:
        return error("Student profile not found.", status=404)

    if "resume" not in request.files:
        return error("No resume file provided.")
    file = request.files["resume"]
    if file.filename == "":
        return error("No file selected.")
    if not allowed_file(file.filename, Config.ALLOWED_EXTENSIONS):
        return error("Only PDF files are allowed.")

    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    safe_name = secure_filename(file.filename)
    unique_name = f"{student['_id']}_{uuid.uuid4().hex[:8]}_{safe_name}"
    file_path = os.path.join(Config.UPLOAD_FOLDER, unique_name)
    file.save(file_path)

    # Enforce size limit post-save (Flask also enforces MAX_CONTENT_LENGTH globally)
    if os.path.getsize(file_path) > Config.MAX_CONTENT_LENGTH:
        os.remove(file_path)
        return error("File too large. Maximum size is 5MB.")

    try:
        parsed = parse_resume(file_path)
    except Exception as exc:  # pdf parsing failure
        os.remove(file_path)
        return error(f"Failed to parse resume: {str(exc)}", status=422)

    resume_doc = {
        "student_id": student["_id"],
        "filename": unique_name,
        "original_filename": safe_name,
        "file_path": file_path,
        "name": parsed["name"],
        "email": parsed["email"],
        "phone": parsed["phone"],
        "skills": parsed["skills"],
        "education": parsed["education"],
        "projects": parsed["projects"],
        "certifications": parsed["certifications"],
        "experience": parsed["experience"],
        "raw_text": parsed["raw_text"][:20000],  # cap stored size
        "uploaded_at": now_utc(),
    }
    resume_id = resumes_col.insert_one(resume_doc).inserted_id

    result = serialize_doc(resume_doc)
    result["_id"] = str(resume_id)
    result.pop("raw_text", None)
    result.pop("file_path", None)
    return success("Resume uploaded and parsed successfully.", result, status=201)


@resume_routes.route("/student/<student_id>", methods=["GET"])
@jwt_required()
def get_student_resume(student_id):
    resume = resumes_col.find_one(
        {"student_id": to_object_id(student_id)}, sort=[("uploaded_at", -1)]
    )
    if not resume:
        return error("No resume found for this student.", status=404)
    result = serialize_doc(resume)
    result.pop("raw_text", None)
    result.pop("file_path", None)
    return success("Resume fetched.", result)


@resume_routes.route("/<resume_id>", methods=["PUT"])
@jwt_required()
@role_required("student")
def edit_parsed_resume(resume_id):
    """Allow a student to correct AI-extracted fields."""
    current_user_id = get_jwt_identity()
    student = students_col.find_one({"user_id": to_object_id(current_user_id)})
    resume = resumes_col.find_one({"_id": to_object_id(resume_id)})
    if not resume:
        return error("Resume not found.", status=404)
    if not student or resume["student_id"] != student["_id"]:
        return error("Access denied.", status=403)

    data = request.get_json(silent=True) or {}
    allowed_fields = ["name", "email", "phone", "skills", "education", "projects", "certifications", "experience"]
    update_doc = {k: v for k, v in data.items() if k in allowed_fields}
    resumes_col.update_one({"_id": resume["_id"]}, {"$set": update_doc})
    updated = resumes_col.find_one({"_id": resume["_id"]})
    result = serialize_doc(updated)
    result.pop("raw_text", None)
    result.pop("file_path", None)
    return success("Resume information updated.", result)


@resume_routes.route("/analyze", methods=["POST"])
@jwt_required()
@role_required("student")
def analyze_resume():
    """Analyze the student's latest resume against a specific job (AI resume screening)."""
    current_user_id = get_jwt_identity()
    student = students_col.find_one({"user_id": to_object_id(current_user_id)})
    if not student:
        return error("Student profile not found.", status=404)

    data = request.get_json(silent=True) or {}
    job_id = data.get("job_id")

    resume = resumes_col.find_one({"student_id": student["_id"]}, sort=[("uploaded_at", -1)])
    if not resume:
        return error("Please upload a resume first.", status=404)

    if job_id:
        job = jobs_col.find_one({"_id": to_object_id(job_id)})
        if not job:
            return error("Job not found.", status=404)
    else:
        job = {"required_skills": [], "description": "", "qualification": "", "experience_required": ""}

    analysis = screen_resume(resume, job)
    analysis_doc = {
        "student_id": student["_id"],
        "resume_id": resume["_id"],
        "job_id": job.get("_id"),
        **analysis,
        "created_at": now_utc(),
    }
    resume_analysis_col.insert_one(analysis_doc)

    return success("Resume analyzed.", serialize_doc(analysis))
