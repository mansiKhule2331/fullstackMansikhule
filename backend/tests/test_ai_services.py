from services.eligibility_service import check_eligibility
from services.resume_screening import screen_resume
from services.job_recommendation import recommend_jobs
from services.interview_ai import generate_questions, evaluate_answer, compile_final_evaluation


def test_eligibility_service_passes_when_criteria_met():
    student = {"cgpa": 8.0, "tenth_percentage": 80, "twelfth_percentage": 80, "backlogs": 0}
    job = {"minimum_cgpa": 7.0, "minimum_tenth": 70, "minimum_twelfth": 70, "backlog_allowed": 0}
    result = check_eligibility(student, job)
    assert result["eligible"] is True


def test_eligibility_service_fails_with_reason():
    student = {"cgpa": 6.0, "tenth_percentage": 60, "twelfth_percentage": 60, "backlogs": 3}
    job = {"minimum_cgpa": 7.5, "minimum_tenth": 70, "minimum_twelfth": 70, "backlog_allowed": 1}
    result = check_eligibility(student, job)
    assert result["eligible"] is False
    assert "CGPA" in result["reason"]


def test_resume_screening_produces_scores_between_0_and_100():
    resume = {"skills": ["python", "flask"], "education": "MCA", "projects": "Built a Flask API",
              "experience": "6 months internship"}
    job = {"required_skills": ["python", "flask", "docker"], "qualification": "MCA",
           "description": "Flask API development", "experience_required": "0-1 years"}
    result = screen_resume(resume, job)
    assert 0 <= result["overall_score"] <= 100
    assert "python" in result["matching_skills"]
    assert "docker" in result["missing_skills"]


def test_job_recommendation_ranks_by_score():
    student = {"cgpa": 8.5, "skills": ["python", "flask"], "department": "CS"}
    resume = {"skills": ["python", "flask"], "education": "MCA", "projects": "", "experience": ""}
    jobs = [
        {"_id": "job1", "company_id": "c1", "status": "open", "title": "Python Dev",
         "required_skills": ["python", "flask"], "minimum_cgpa": 6, "description": "", "qualification": "",
         "experience_required": ""},
        {"_id": "job2", "company_id": "c2", "status": "open", "title": "Java Dev",
         "required_skills": ["java", "spring"], "minimum_cgpa": 6, "description": "", "qualification": "",
         "experience_required": ""},
    ]
    results = recommend_jobs(student, resume, jobs)
    assert results[0]["title"] == "Python Dev"
    assert results[0]["match_score"] >= results[1]["match_score"]


def test_ai_interview_question_generation_includes_hr_questions():
    questions = generate_questions("Python Developer", ["python", "flask"], ["python"])
    assert len(questions["hr_questions"]) == 5
    assert len(questions["technical_questions"]) >= 3


def test_ai_interview_evaluation_pipeline():
    evaluations = [
        evaluate_answer("Tell me about yourself.",
                         "I am a final year MCA student with strong Python and Flask skills, "
                         "and I have built several full stack projects.", is_technical=False),
        evaluate_answer("Explain Python decorators.",
                         "A decorator wraps a function to add extra behavior without modifying it.",
                         is_technical=True, related_skills=["python", "decorator"]),
    ]
    report = compile_final_evaluation(evaluations)
    assert 0 <= report["overall_score"] <= 100
    assert "overall_feedback" in report
