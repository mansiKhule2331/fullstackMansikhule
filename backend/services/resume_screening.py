"""
resume_screening.py
--------------------
AI-assisted candidate matching between a parsed resume and a job posting.

IMPORTANT: this produces an assistive similarity/match score only. It does
NOT make an autonomous hiring decision - recruiters/admins always make the
final call. All screening results should be presented as "AI Match Score",
never as "AI Decision".
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def _tfidf_similarity(text_a: str, text_b: str) -> float:
    """Return cosine similarity (0-100) between two text blobs using TF-IDF."""
    text_a = (text_a or "").strip()
    text_b = (text_b or "").strip()
    if not text_a or not text_b:
        return 0.0
    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform([text_a, text_b])
        sim = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
        return round(float(sim) * 100, 2)
    except ValueError:
        # happens if vocabulary is empty after stop-word removal
        return 0.0


def _skill_match(resume_skills: list, required_skills: list) -> dict:
    resume_set = {s.lower().strip() for s in resume_skills or []}
    required_set = {s.lower().strip() for s in required_skills or []}

    if not required_set:
        return {"score": 100.0, "matching": [], "missing": []}

    matching = sorted(resume_set & required_set)
    missing = sorted(required_set - resume_set)
    score = round((len(matching) / len(required_set)) * 100, 2)
    return {"score": score, "matching": matching, "missing": missing}


def screen_resume(resume: dict, job: dict) -> dict:
    """
    Compare a parsed resume document against a job document.

    resume: dict with keys skills, education, projects, experience, cleaned_text
    job: dict with keys required_skills, description, qualification, experience_required

    Returns a breakdown of sub-scores plus a weighted overall score.
    """
    skill_result = _skill_match(resume.get("skills", []), job.get("required_skills", []))

    education_score = _tfidf_similarity(
        resume.get("education", ""), job.get("qualification", "")
    )
    project_score = _tfidf_similarity(
        resume.get("projects", ""), job.get("description", "")
    )
    experience_score = _tfidf_similarity(
        resume.get("experience", ""), job.get("experience_required", "")
    )

    # Weighted overall score
    weights = {"skill": 0.45, "education": 0.20, "project": 0.20, "experience": 0.15}
    overall = (
        skill_result["score"] * weights["skill"]
        + education_score * weights["education"]
        + project_score * weights["project"]
        + experience_score * weights["experience"]
    )

    return {
        "skill_score": skill_result["score"],
        "matching_skills": skill_result["matching"],
        "missing_skills": skill_result["missing"],
        "education_score": education_score,
        "project_score": project_score,
        "experience_score": experience_score,
        "overall_score": round(overall, 2),
    }
