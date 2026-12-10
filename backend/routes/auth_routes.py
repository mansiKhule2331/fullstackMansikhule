"""Authentication routes: register, login, current user."""
from flask import Blueprint, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
import bcrypt

from db import users_col, students_col, companies_col
from utils.validators import is_valid_email, is_valid_password, require_fields
from utils.helpers import success, error, now_utc, serialize_doc, to_object_id

auth_routes = Blueprint("auth_routes", __name__)

VALID_ROLES = {"student", "recruiter", "admin"}


@auth_routes.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}

    missing = require_fields(data, ["name", "email", "password", "role"])
    if missing:
        return error(f"Missing required fields: {', '.join(missing)}")

    role = data["role"].lower().strip()
    if role not in VALID_ROLES or role == "admin":
        return error("Invalid role. Must be 'student' or 'recruiter'.")

    if not is_valid_email(data["email"]):
        return error("Invalid email address.")

    if not is_valid_password(data["password"]):
        return error("Password must be at least 6 characters long.")

    if users_col.find_one({"email": data["email"].lower().strip()}):
        return error("An account with this email already exists.")

    hashed_pw = bcrypt.hashpw(data["password"].encode("utf-8"), bcrypt.gensalt())

    user_doc = {
        "name": data["name"].strip(),
        "email": data["email"].lower().strip(),
        "password": hashed_pw,
        "role": role,
        "status": "active" if role == "student" else "pending",  # recruiters need admin approval
        "created_at": now_utc(),
    }
    user_id = users_col.insert_one(user_doc).inserted_id

    # Create the role-specific profile document
    if role == "student":
        students_col.insert_one({
            "user_id": user_id,
            "roll_no": data.get("roll_no", ""),
            "course": data.get("course", ""),
            "department": data.get("department", ""),
            "academic_year": data.get("academic_year", ""),
            "cgpa": data.get("cgpa", 0),
            "tenth_percentage": data.get("tenth_percentage", 0),
            "twelfth_percentage": data.get("twelfth_percentage", 0),
            "backlogs": data.get("backlogs", 0),
            "skills": data.get("skills", []),
            "certifications": data.get("certifications", []),
            "projects": data.get("projects", []),
            "experience": data.get("experience", []),
            "phone": data.get("phone", ""),
            "address": data.get("address", ""),
            "created_at": now_utc(),
            "updated_at": now_utc(),
        })
    elif role == "recruiter":
        companies_col.insert_one({
            "user_id": user_id,
            "company_name": data.get("company_name", ""),
            "email": data["email"].lower().strip(),
            "phone": data.get("phone", ""),
            "industry": data.get("industry", ""),
            "location": data.get("location", ""),
            "website": data.get("website", ""),
            "description": data.get("description", ""),
            "status": "pending",  # requires admin approval before posting jobs
            "created_at": now_utc(),
        })

    return success("Registration successful.", {"user_id": str(user_id), "role": role}, status=201)


@auth_routes.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    missing = require_fields(data, ["email", "password"])
    if missing:
        return error(f"Missing required fields: {', '.join(missing)}")

    user = users_col.find_one({"email": data["email"].lower().strip()})
    if not user:
        return error("Invalid email or password.", status=401)

    if not bcrypt.checkpw(data["password"].encode("utf-8"), user["password"]):
        return error("Invalid email or password.", status=401)

    if user.get("status") == "rejected":
        return error("Your account has been rejected by the placement office.", status=403)

    additional_claims = {"role": user["role"], "name": user["name"]}
    access_token = create_access_token(identity=str(user["_id"]), additional_claims=additional_claims)

    return success("Login successful.", {
        "token": access_token,
        "user": {
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"],
            "role": user["role"],
            "status": user.get("status", "active"),
        },
    })


@auth_routes.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = users_col.find_one({"_id": to_object_id(user_id)})
    if not user:
        return error("User not found.", status=404)
    return success("Current user fetched.", serialize_doc(user))
