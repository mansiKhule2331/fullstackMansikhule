"""
MongoDB connection singleton using PyMongo.
Import `db` from this module anywhere you need collection access.
"""
from pymongo import MongoClient
from config import Config

_client = MongoClient(Config.MONGO_URI, serverSelectionTimeoutMS=5000)
db = _client[Config.DB_NAME]

# Collections
users_col = db["users"]
students_col = db["students"]
companies_col = db["companies"]
jobs_col = db["jobs"]
applications_col = db["applications"]
resumes_col = db["resumes"]
resume_analysis_col = db["resume_analysis"]
recommendations_col = db["recommendations"]
interviews_col = db["interviews"]
ai_interviews_col = db["ai_interviews"]
notifications_col = db["notifications"]
placements_col = db["placements"]


def init_indexes():
    """Create indexes required for correctness and performance. Call once at startup."""
    users_col.create_index("email", unique=True)
    students_col.create_index("user_id", unique=True)
    companies_col.create_index("user_id", unique=True)
    jobs_col.create_index("company_id")
    applications_col.create_index([("student_id", 1), ("job_id", 1)], unique=True)
    notifications_col.create_index("user_id")
    placements_col.create_index("student_id")
