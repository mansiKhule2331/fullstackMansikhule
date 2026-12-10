"""AI-powered routes: resume screening, job recommendations, AI interview chatbot."""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from db import (
    students_col, resumes_col, jobs_col, applications_col,
    recommendations_col, ai_interviews_col, companies_col,
)
from middleware.auth_middleware import role_required
from services.resume_screening import screen_resume
from services.job_recommendation import recommend_jobs
from services.interview_ai import generate_questions, evaluate_answer, compile_final_evaluation
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

ai_routes = Blueprint("ai_routes", __name__)


# ---------------------------------------------------------------------------
# AI Resume Screening (recruiter-facing: screen a specific candidate for a job)
# ---------------------------------------------------------------------------
@ai_routes.route("/resume-screen", methods=["POST"])
@jwt_required()
@role_required("recruiter", "admin")
def resume_screen():
    data = request.get_json(silent=True) or {}
    application_id = data.get("application_id")
    if not application_id:
        return error("application_id is required.")

    app = applications_col.find_one({"_id": to_object_id(application_id)})
    if not app:
        return error("Application not found.", status=404)

    resume = resumes_col.find_one({"_id": app.get("resume_id")}) if app.get("resume_id") else None
    if not resume:
        return error("Candidate has not uploaded a resume.", status=404)

    job = jobs_col.find_one({"_id": app["job_id"]})
    if not job:
        return error("Job not found.", status=404)

    result = screen_resume(resume, job)
    return success("AI screening complete. This is an assistive match score, not a hiring decision.", result)


# ---------------------------------------------------------------------------
# AI Job Recommendations (student-facing)
# ---------------------------------------------------------------------------
@ai_routes.route("/job-recommendations/<student_id>", methods=["GET"])
@jwt_required()
def job_recommendations(student_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    student = students_col.find_one({"_id": to_object_id(student_id)})
    if not student:
        return error("Student not found.", status=404)
    if claims.get("role") == "student" and str(student["user_id"]) != current_user_id:
        return error("Access denied.", status=403)

    resume = resumes_col.find_one({"student_id": student["_id"]}, sort=[("uploaded_at", -1)])
    jobs = list(jobs_col.find({"status": {"$in": ["open", "active"]}}))

    recommendations = recommend_jobs(student, resume or {}, jobs)

    # cache latest recommendations for the dashboard
    recommendations_col.update_one(
        {"student_id": student["_id"]},
        {"$set": {"student_id": student["_id"], "results": recommendations, "generated_at": now_utc()}},
        upsert=True,
    )

    # enrich with company + title info for display
    enriched = []
    for rec in recommendations[:20]:
        job = jobs_col.find_one({"_id": to_object_id(rec["job_id"])})
        company = companies_col.find_one({"_id": job["company_id"]}) if job else None
        rec["company_name"] = company.get("company_name") if company else "Unknown"
        enriched.append(rec)

    return success("Job recommendations generated.", enriched)


# ---------------------------------------------------------------------------
# AI Preliminary Interview
# ---------------------------------------------------------------------------
@ai_routes.route("/interview/start", methods=["POST"])
@jwt_required()
@role_required("student")
def start_ai_interview():
    current_user_id = get_jwt_identity()
    student = students_col.find_one({"user_id": to_object_id(current_user_id)})
    if not student:
        return error("Student profile not found.", status=404)

    data = request.get_json(silent=True) or {}
    job_id = data.get("job_id")
    job = jobs_col.find_one({"_id": to_object_id(job_id)}) if job_id else None
    job_title = job.get("title") if job else "General"
    required_skills = job.get("required_skills", []) if job else []

    questions = generate_questions(job_title, required_skills, student.get("skills", []))

    session_doc = {
        "student_id": student["_id"],
        "job_id": job["_id"] if job else None,
        "questions": questions,
        "answers": [],
        "status": "in_progress",
        "started_at": now_utc(),
    }
    session_id = ai_interviews_col.insert_one(session_doc).inserted_id

    return success("AI interview started.", {
        "session_id": str(session_id),
        "questions": questions,
    }, status=201)


@ai_routes.route("/interview/answer", methods=["POST"])
@jwt_required()
@role_required("student")
def submit_ai_interview_answer():
    data = request.get_json(silent=True) or {}
    session_id = data.get("session_id")
    question = data.get("question")
    answer = data.get("answer", "")
    is_technical = bool(data.get("is_technical", False))

    session = ai_interviews_col.find_one({"_id": to_object_id(session_id)})
    if not session:
        return error("Interview session not found.", status=404)

    student = students_col.find_one({"_id": session["student_id"]})
    related_skills = student.get("skills", []) if student else []

    evaluation = evaluate_answer(question, answer, is_technical, related_skills)

    ai_interviews_col.update_one(
        {"_id": session["_id"]},
        {"$push": {"answers": evaluation}},
    )

    return success("Answer recorded.", {
        "relevance_score": evaluation["relevance_score"],
        "communication_score": evaluation["communication_score"],
    })


@ai_routes.route("/interview/evaluate", methods=["POST"])
@jwt_required()
@role_required("student")
def evaluate_ai_interview():
    data = request.get_json(silent=True) or {}
    session_id = data.get("session_id")

    session = ai_interviews_col.find_one({"_id": to_object_id(session_id)})
    if not session:
        return error("Interview session not found.", status=404)

    final_report = compile_final_evaluation(session.get("answers", []))

    ai_interviews_col.update_one(
        {"_id": session["_id"]},
        {"$set": {"status": "completed", "final_report": final_report, "completed_at": now_utc()}},
    )

    return success("Interview evaluated.", final_report)


@ai_routes.route("/interview/<student_id>", methods=["GET"])
@jwt_required()
def get_ai_interview_history(student_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    student = students_col.find_one({"_id": to_object_id(student_id)})
    if not student:
        return error("Student not found.", status=404)
    if claims.get("role") == "student" and str(student["user_id"]) != current_user_id:
        return error("Access denied.", status=403)

    sessions = list(
        ai_interviews_col.find({"student_id": student["_id"]}).sort("started_at", -1)
    )
    return success("AI interview history fetched.", serialize_doc(sessions))
