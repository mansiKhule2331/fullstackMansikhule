from tests.conftest import register_and_login


def test_student_me_endpoint_returns_own_profile(client):
    token, user = register_and_login(client, role="student", email="myprofile@test.com",
                                      extra={"roll_no": "MCA999"})
    resp = client.get("/api/students/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    data = resp.get_json()["data"]
    assert data["email"] == "myprofile@test.com"
    assert data["roll_no"] == "MCA999"


def test_recruiter_me_endpoint_returns_own_company(client):
    token, user = register_and_login(client, role="recruiter", email="mycompany@test.com",
                                      extra={"company_name": "MyCo"})
    resp = client.get("/api/companies/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    data = resp.get_json()["data"]
    assert data["company_name"] == "MyCo"
    assert data["status"] == "pending"


def test_recruiter_can_list_own_jobs_including_pending(client):
    from db import companies_col
    from bson import ObjectId
    token, user = register_and_login(client, role="recruiter", email="jobsowner@test.com",
                                      extra={"company_name": "JobsCo"})
    companies_col.update_one({"user_id": ObjectId(user["id"])}, {"$set": {"status": "approved"}})

    client.post("/api/jobs", json={
        "title": "Backend Dev", "description": "desc", "required_skills": ["python"],
        "deadline": "2027-01-01",
    }, headers={"Authorization": f"Bearer {token}"})

    resp = client.get("/api/jobs/mine", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    jobs = resp.get_json()["data"]
    assert len(jobs) == 1
    assert jobs[0]["status"] == "pending"  # visible here even though not public yet
