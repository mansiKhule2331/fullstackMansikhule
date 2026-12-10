"""
Shared pytest fixtures.

Tests run against an in-memory MongoDB (mongomock) so they never touch your
real database and require no MongoDB server to be running.
"""
import sys
import os
import pytest
import mongomock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Patch pymongo.MongoClient BEFORE the app/db modules are imported anywhere.
import pymongo
pymongo.MongoClient = mongomock.MongoClient

from app import create_app  # noqa: E402
import db as db_module  # noqa: E402


@pytest.fixture()
def app():
    flask_app = create_app()
    flask_app.config.update({"TESTING": True})
    yield flask_app


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture(autouse=True)
def clean_db():
    """Clear all collections before every test for isolation."""
    for col in [
        db_module.users_col, db_module.students_col, db_module.companies_col,
        db_module.jobs_col, db_module.applications_col, db_module.resumes_col,
        db_module.resume_analysis_col, db_module.recommendations_col,
        db_module.interviews_col, db_module.ai_interviews_col,
        db_module.notifications_col, db_module.placements_col,
    ]:
        col.delete_many({})
    yield


def register_and_login(client, role="student", email="test@example.com", extra=None):
    payload = {"name": "Test User", "email": email, "password": "password123", "role": role}
    if extra:
        payload.update(extra)
    client.post("/api/auth/register", json=payload)
    resp = client.post("/api/auth/login", json={"email": email, "password": "password123"})
    return resp.get_json()["data"]["token"], resp.get_json()["data"]["user"]
