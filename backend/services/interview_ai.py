"""
interview_ai.py
-----------------
Generates a preliminary AI interview (technical + HR questions) and evaluates
free-text answers using local NLP (keyword coverage, TF-IDF relevance,
communication heuristics).

No external LLM is required, so the project runs fully offline. The code is
structured so an external LLM API (e.g. Anthropic's Claude) can be dropped in
later by replacing `evaluate_answer()` / `generate_technical_questions()`
internals without touching the routes.
"""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

HR_QUESTIONS = [
    "Tell me about yourself.",
    "Why should we hire you?",
    "What are your strengths?",
    "What are your weaknesses?",
    "Where do you see yourself in five years?",
]

# Simple technical question bank keyed by skill keyword.
TECHNICAL_QUESTION_BANK = {
    "python": [
        "Explain the difference between a list and a tuple in Python.",
        "What are Python decorators and when would you use one?",
    ],
    "java": [
        "Explain the difference between an interface and an abstract class in Java.",
        "What is the purpose of the JVM?",
    ],
    "react": [
        "Explain the difference between state and props in React.",
        "What are React hooks and why were they introduced?",
    ],
    "flask": [
        "How does routing work in Flask?",
        "How would you handle authentication in a Flask API?",
    ],
    "mongodb": [
        "What is the difference between MongoDB and a relational database?",
        "Explain how indexes improve MongoDB query performance.",
    ],
    "sql": [
        "What is a JOIN in SQL and name two types.",
        "Explain the difference between WHERE and HAVING clauses.",
    ],
    "machine learning": [
        "Explain the difference between supervised and unsupervised learning.",
        "What is overfitting and how can it be reduced?",
    ],
    "data structures": [
        "Explain the difference between a stack and a queue.",
        "What is the time complexity of searching in a balanced binary search tree?",
    ],
}

GENERIC_TECHNICAL_QUESTIONS = [
    "Describe a challenging technical problem you solved recently.",
    "How do you approach debugging an issue you've never seen before?",
    "Explain a project from your resume in technical detail.",
]


def generate_questions(job_title: str, job_required_skills: list, student_skills: list) -> dict:
    """Build a list of technical + HR questions tailored to the job & candidate."""
    overlap_skills = [s for s in (job_required_skills or []) if s.lower() in
                       {sk.lower() for sk in (student_skills or [])}]
    focus_skills = overlap_skills or (job_required_skills or [])

    technical_questions = []
    for skill in focus_skills:
        bank = TECHNICAL_QUESTION_BANK.get(skill.lower())
        if bank:
            technical_questions.extend(bank)
        if len(technical_questions) >= 4:
            break

    while len(technical_questions) < 3:
        technical_questions.append(
            GENERIC_TECHNICAL_QUESTIONS[len(technical_questions) % len(GENERIC_TECHNICAL_QUESTIONS)]
        )

    return {
        "job_title": job_title,
        "technical_questions": technical_questions[:4],
        "hr_questions": HR_QUESTIONS,
    }


def _relevance_score(answer: str, question: str) -> float:
    answer = (answer or "").strip()
    question = (question or "").strip()
    if not answer:
        return 0.0
    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform([answer, question])
        sim = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
        return round(float(sim) * 100, 2)
    except ValueError:
        return 0.0


def _communication_score(answer: str) -> float:
    """Heuristic communication score based on length, sentence structure, filler words."""
    answer = (answer or "").strip()
    if not answer:
        return 0.0

    words = answer.split()
    word_count = len(words)
    sentences = re.split(r"[.!?]+", answer)
    sentence_count = len([s for s in sentences if s.strip()])

    filler_words = ["um", "uh", "like", "you know", "basically", "actually"]
    filler_count = sum(answer.lower().count(f) for f in filler_words)

    length_score = min(100, (word_count / 60) * 100)  # ~60 words = full marks
    structure_score = 100 if sentence_count >= 2 else 60 if sentence_count == 1 else 20
    filler_penalty = min(30, filler_count * 5)

    score = (length_score * 0.5 + structure_score * 0.5) - filler_penalty
    return round(max(0, min(100, score)), 2)


def _technical_score(answer: str, skill_keywords: list) -> float:
    """Keyword-coverage based technical accuracy proxy."""
    answer_lower = (answer or "").lower()
    if not answer_lower:
        return 0.0
    if not skill_keywords:
        return round(min(100, len(answer_lower.split()) * 2), 2)
    hits = sum(1 for kw in skill_keywords if kw.lower() in answer_lower)
    coverage = hits / max(len(skill_keywords), 1)
    # blend coverage with answer substance (length) so short lucky keyword-drops don't win
    substance = min(1.0, len(answer_lower.split()) / 40)
    return round(min(100, (coverage * 0.7 + substance * 0.3) * 100), 2)


def evaluate_answer(question: str, answer: str, is_technical: bool, related_skills: list = None) -> dict:
    relevance = _relevance_score(answer, question)
    communication = _communication_score(answer)
    technical = _technical_score(answer, related_skills or []) if is_technical else relevance

    return {
        "question": question,
        "answer": answer,
        "relevance_score": relevance,
        "communication_score": communication,
        "technical_score": technical if is_technical else None,
    }


def compile_final_evaluation(answer_evaluations: list) -> dict:
    """Aggregate per-question evaluations into an overall interview report."""
    if not answer_evaluations:
        return {
            "technical_score": 0, "communication_score": 0, "relevance_score": 0,
            "overall_score": 0, "strengths": [], "areas_for_improvement": [],
            "suggested_topics": [], "overall_feedback": "No answers were submitted.",
        }

    technical_scores = [e["technical_score"] for e in answer_evaluations if e.get("technical_score") is not None]
    communication_scores = [e["communication_score"] for e in answer_evaluations]
    relevance_scores = [e["relevance_score"] for e in answer_evaluations]

    avg_technical = round(sum(technical_scores) / len(technical_scores), 2) if technical_scores else 0
    avg_communication = round(sum(communication_scores) / len(communication_scores), 2) if communication_scores else 0
    avg_relevance = round(sum(relevance_scores) / len(relevance_scores), 2) if relevance_scores else 0
    overall = round(avg_technical * 0.4 + avg_communication * 0.3 + avg_relevance * 0.3, 2)

    strengths, improvements, topics = [], [], []

    if avg_technical >= 70:
        strengths.append("Good understanding of the required technical concepts")
    else:
        improvements.append("Strengthen core technical fundamentals for this role")
        topics.append("Review key concepts related to the job's required skills")

    if avg_communication >= 70:
        strengths.append("Clear and well-structured communication")
    else:
        improvements.append("Explain technical concepts more clearly and concisely")

    if avg_relevance >= 70:
        strengths.append("Answers stayed relevant and on-topic")
    else:
        improvements.append("Focus answers more directly on what is being asked")

    if not strengths:
        strengths.append("Completed the interview and attempted all questions")

    feedback = (
        f"Overall you scored {overall}%. "
        + ("Strong performance overall." if overall >= 75 else
           "Solid attempt with room to grow." if overall >= 50 else
           "Consider more practice before real interviews.")
    )

    return {
        "technical_score": avg_technical,
        "communication_score": avg_communication,
        "relevance_score": avg_relevance,
        "overall_score": overall,
        "strengths": strengths,
        "areas_for_improvement": improvements,
        "suggested_topics": topics,
        "overall_feedback": feedback,
    }
