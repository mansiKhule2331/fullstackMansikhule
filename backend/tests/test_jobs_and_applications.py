from tests.conftest import register_and_login
from db import students_col, jobs_col
from bson import ObjectId


def _make_job(client, recruiter_token):
    resp = client.post("/api/jobs", json={
        "title": "Python Developer", "description": "Build APIs with Flask.",
        "required_skills": ["python", "flask"], "minimum_cgpa": 7.0,
        "minimum_tenth": 70, "minimum_twelfth": 70, "backlog_allowed": 0,
        "qualification": "MCA", "experience_required": "0-1 years",
        "salary": "6 LPA", "location": "Pune", "deadline": "2027-01-01",
    }, headers={"Authorization": f"Bearer {recruiter_token}"})
    return resp


def test_job_creation_requires_approved_company(client):
    r_token, r_user = register_and_login(client, role="recruiter", email="hr@company.com",
                                          extra={"company_name": "TestCo"})
    resp = _make_job(client, r_token)
    # company starts as "pending" -> should be blocked
    assert resp.status_code == 403


def test_job_creation_after_company_approval(client):
    r_token, r_user = register_and_login(client, role="recruiter", email="hr2@company.com",
                                          extra={"company_name": "TestCo2"})
    from db import companies_col
    companies_col.update_one({"user_id": ObjectId(r_user["id"])}, {"$set": {"status": "approved"}})

    resp = _make_job(client, r_token)
    assert resp.status_code == 201


def test_eligibility_check_blocks_low_cgpa_student(client):
    r_token, r_user = register_and_login(client, role="recruiter", email="hr3@company.com",
                                          extra={"company_name": "TestCo3"})
    from db import companies_col
    companies_col.update_one({"user_id": ObjectId(r_user["id"])}, {"$set": {"status": "approved"}})
    job_resp = _make_job(client, r_token)
    job_id = job_resp.get_json()["data"]["job_id"]

    s_token, s_user = register_and_login(client, role="student", email="lowcgpa@test.com",
                                          extra={"cgpa": 5.0, "tenth_percentage": 60, "twelfth_percentage": 60})

    resp = client.post(f"/api/jobs/{job_id}/check-eligibility",
                        headers={"Authorization": f"Bearer {s_token}"})
    assert resp.status_code == 200
    assert resp.get_json()["data"]["eligible"] is False


def test_eligible_student_can_apply_and_duplicate_blocked(client):
    r_token, r_user = register_and_login(client, role="recruiter", email="hr4@company.com",
                                          extra={"company_name": "TestCo4"})
    from db import companies_col
    companies_col.update_one({"user_id": ObjectId(r_user["id"])}, {"$set": {"status": "approved"}})
    job_resp = _make_job(client, r_token)
    job_id = job_resp.get_json()["data"]["job_id"]
    jobs_col.update_one({"_id": ObjectId(job_id)}, {"$set": {"status": "open"}})

    s_token, s_user = register_and_login(client, role="student", email="eligible@test.com",
                                          extra={"cgpa": 8.5, "tenth_percentage": 85, "twelfth_percentage": 85})

    apply_resp = client.post("/api/applications", json={"job_id": job_id},
                              headers={"Authorization": f"Bearer {s_token}"})
    assert apply_resp.status_code == 201

    duplicate_resp = client.post("/api/applications", json={"job_id": job_id},
                                  headers={"Authorization": f"Bearer {s_token}"})
    assert duplicate_resp.status_code == 409
