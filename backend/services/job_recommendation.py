"""
job_recommendation.py
----------------------
Recommends jobs to a student by combining:
  - Eligibility filtering (rule-based, via eligibility_service)
  - TF-IDF / cosine similarity of skills, projects & experience
  - CGPA closeness scoring
Produces a ranked list with a human-readable reason string.
"""
from services.resume_screening import _tfidf_similarity, _skill_match
from services.eligibility_service import check_eligibility

WEIGHTS = {
    "skills": 0.40,
    "education": 0.20,
    "cgpa": 0.15,
    "projects": 0.15,
    "experience": 0.10,
}


def _cgpa_score(student_cgpa, min_cgpa):
    try:
        student_cgpa = float(student_cgpa)
        min_cgpa = float(min_cgpa) if min_cgpa not in (None, "") else 0
    except (TypeError, ValueError):
        return 0.0
    if student_cgpa <= 0:
        return 0.0
    if student_cgpa >= min_cgpa:
        # reward comfortably clearing the bar, cap at 100
        margin = min(student_cgpa - min_cgpa, 3)
        return round(min(100, 80 + margin * 6.6), 2)
    return round(max(0, (student_cgpa / max(min_cgpa, 0.1)) * 60), 2)


def _build_reason(matching_skills, missing_skills, eligible):
    if not eligible:
        return "You currently do not meet the eligibility criteria for this job."
    if matching_skills:
        skill_txt = ", ".join(s.title() for s in matching_skills[:4])
        reason = f"Your {skill_txt} skills strongly match this job."
    else:
        reason = "Your academic profile matches this job's requirements."
    if missing_skills:
        reason += f" Consider strengthening: {', '.join(m.title() for m in missing_skills[:3])}."
    return reason


def recommend_jobs(student: dict, resume: dict, jobs: list) -> list:
    """
    student: student profile dict (cgpa, tenth_percentage, twelfth_percentage,
             backlogs, department, course, skills)
    resume: parsed resume dict (skills, projects, experience, education) - may be empty
    jobs: list of job documents (open jobs only, ideally)

    Returns list of dicts sorted by match score, descending, each containing:
        job_id, title, company, match_score, matching_skills, missing_skills,
        eligible, reason
    """
    resume = resume or {}
    student_skills = list(set((resume.get("skills") or []) + (student.get("skills") or [])))

    results = []
    for job in jobs:
        if job.get("status") not in ("open", "active", None):
            continue

        eligibility = check_eligibility(student, job)

        skill_result = _skill_match(student_skills, job.get("required_skills", []))
        education_score = _tfidf_similarity(resume.get("education", ""), job.get("qualification", ""))
        cgpa_score = _cgpa_score(student.get("cgpa"), job.get("minimum_cgpa"))
        project_score = _tfidf_similarity(resume.get("projects", ""), job.get("description", ""))
        experience_score = _tfidf_similarity(resume.get("experience", ""), job.get("experience_required", ""))

        overall = (
            skill_result["score"] * WEIGHTS["skills"]
            + education_score * WEIGHTS["education"]
            + cgpa_score * WEIGHTS["cgpa"]
            + project_score * WEIGHTS["projects"]
            + experience_score * WEIGHTS["experience"]
        )

        # Ineligible jobs are still shown (transparency) but penalized in ranking.
        if not eligibility["eligible"]:
            overall *= 0.5

        results.append({
            "job_id": str(job.get("_id")),
            "title": job.get("title"),
            "company_id": str(job.get("company_id")),
            "match_score": round(overall, 2),
            "matching_skills": skill_result["matching"],
            "missing_skills": skill_result["missing"],
            "eligible": eligibility["eligible"],
            "eligibility_reason": eligibility["reason"],
            "reason": _build_reason(skill_result["matching"], skill_result["missing"], eligibility["eligible"]),
        })

    results.sort(key=lambda r: r["match_score"], reverse=True)
    return results
