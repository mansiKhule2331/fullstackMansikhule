"""Recruiter / company profile routes."""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from db import companies_col
from middleware.auth_middleware import role_required
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

recruiter_routes = Blueprint("recruiter_routes", __name__)


@recruiter_routes.route("/me", methods=["GET"])
@jwt_required()
@role_required("recruiter")
def get_my_company():
    current_user_id = get_jwt_identity()
    company = companies_col.find_one({"user_id": to_object_id(current_user_id)})
    if not company:
        return error("Company profile not found.", status=404)
    return success("Company profile fetched.", serialize_doc(company))


@recruiter_routes.route("", methods=["GET"])
@jwt_required()
@role_required("admin", "student")
def list_companies():
    """Admin: manage companies. Students: browse companies (approved only)."""
    claims = get_jwt()
    query = {} if claims.get("role") == "admin" else {"status": "approved"}
    companies = list(companies_col.find(query))
    return success("Companies fetched.", serialize_doc(companies))


@recruiter_routes.route("/<company_id>", methods=["GET"])
@jwt_required()
def get_company(company_id):
    company = companies_col.find_one({"_id": to_object_id(company_id)})
    if not company:
        return error("Company not found.", status=404)
    return success("Company fetched.", serialize_doc(company))


@recruiter_routes.route("/<company_id>", methods=["PUT"])
@jwt_required()
@role_required("recruiter", "admin")
def update_company(company_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()

    company = companies_col.find_one({"_id": to_object_id(company_id)})
    if not company:
        return error("Company not found.", status=404)

    if claims.get("role") == "recruiter" and str(company["user_id"]) != current_user_id:
        return error("Access denied.", status=403)

    data = request.get_json(silent=True) or {}
    allowed_fields = ["company_name", "phone", "industry", "location", "website", "description"]
    if claims.get("role") == "admin":
        allowed_fields.append("status")  # admin can approve/reject

    update_doc = {k: v for k, v in data.items() if k in allowed_fields}
    companies_col.update_one({"_id": company["_id"]}, {"$set": update_doc})
    updated = companies_col.find_one({"_id": company["_id"]})
    return success("Company profile updated.", serialize_doc(updated))
