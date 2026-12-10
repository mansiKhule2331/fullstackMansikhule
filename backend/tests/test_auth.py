from tests.conftest import register_and_login


def test_register_student_success(client):
    resp = client.post("/api/auth/register", json={
        "name": "Aarav Sharma", "email": "aarav@test.com", "password": "password123",
        "role": "student",
    })
    assert resp.status_code == 201
    assert resp.get_json()["success"] is True


def test_register_duplicate_email_fails(client):
    payload = {"name": "A", "email": "dupe@test.com", "password": "password123", "role": "student"}
    client.post("/api/auth/register", json=payload)
    resp = client.post("/api/auth/register", json=payload)
    assert resp.status_code == 400
    assert resp.get_json()["success"] is False


def test_register_missing_fields(client):
    resp = client.post("/api/auth/register", json={"email": "x@test.com"})
    assert resp.status_code == 400


def test_login_success_and_jwt_returned(client):
    client.post("/api/auth/register", json={
        "name": "Diya", "email": "diya@test.com", "password": "password123", "role": "student",
    })
    resp = client.post("/api/auth/login", json={"email": "diya@test.com", "password": "password123"})
    assert resp.status_code == 200
    data = resp.get_json()["data"]
    assert "token" in data
    assert data["user"]["role"] == "student"


def test_login_wrong_password_fails(client):
    client.post("/api/auth/register", json={
        "name": "Rohan", "email": "rohan@test.com", "password": "password123", "role": "student",
    })
    resp = client.post("/api/auth/login", json={"email": "rohan@test.com", "password": "wrongpass"})
    assert resp.status_code == 401


def test_get_current_user_requires_token(client):
    resp = client.get("/api/auth/me")
    assert resp.status_code == 401


def test_get_current_user_with_valid_token(client):
    token, user = register_and_login(client, role="student", email="me@test.com")
    resp = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    assert resp.get_json()["data"]["email"] == "me@test.com"
