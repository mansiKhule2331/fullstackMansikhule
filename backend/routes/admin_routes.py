"""Admin / placement-officer routes: approvals, reports, analytics."""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from db import (
    users_col, students_col, companies_col, jobs_col, applications_col,
    interviews_col, placements_col, notifications_col,
)
from middleware.auth_middleware import role_required
from utils.helpers import success, error, serialize_doc, to_object_id, now_utc

admin_routes = Blueprint("admin_routes", __name__)


@admin_routes.route("/dashboard", methods=["GET"])
@jwt_required()
@role_required("admin")
def dashboard_summary():
    total_students = students_col.count_documents({})
    total_companies = companies_col.count_documents({})
    active_jobs = jobs_col.count_documents({"status": {"$in": ["open", "active"]}})
    total_applications = applications_col.count_documents({})
    total_interviews = interviews_col.count_documents({})
    placed_students = placements_col.count_documents({})
    placement_pct = round((placed_students / total_students) * 100, 2) if total_students else 0

    return success("Dashboard summary fetched.", {
        "total_students": total_students,
        "total_companies": total_companies,
        "active_jobs": active_jobs,
        "total_applications": total_applications,
        "total_interviews": total_interviews,
        "placed_students": placed_students,
        "placement_percentage": placement_pct,
    })


# ---------------------------------------------------------------------------
# Student management
# ---------------------------------------------------------------------------
@admin_routes.route("/students", methods=["GET"])
@jwt_required()
@role_required("admin")
def admin_list_students():
    students = list(students_col.find())
    enriched = []
    for s in students:
        user = users_col.find_one({"_id": s["user_id"]})
        item = serialize_doc(s)
        item["name"] = user.get("name") if user else "Unknown"
        item["email"] = user.get("email") if user else "Unknown"
        item["status"] = user.get("status") if user else "unknown"
        enriched.append(item)
    return success("Students fetched.", enriched)


@admin_routes.route("/students/<student_id>/verify", methods=["PUT"])
@jwt_required()
@role_required("admin")
def verify_student(student_id):
    student = students_col.find_one({"_id": to_object_id(student_id)})
    if not student:
        return error("Student not found.", status=404)
    users_col.update_one({"_id": student["user_id"]}, {"$set": {"status": "active"}})
    return success("Student verified.")


# ---------------------------------------------------------------------------
# Company management
# ---------------------------------------------------------------------------
@admin_routes.route("/companies", methods=["GET"])
@jwt_required()
@role_required("admin")
def admin_list_companies():
    companies = list(companies_col.find())
    return success("Companies fetched.", serialize_doc(companies))


@admin_routes.route("/companies/<company_id>/approve", methods=["PUT"])
@jwt_required()
@role_required("admin")
def approve_company(company_id):
    company = companies_col.find_one({"_id": to_object_id(company_id)})
    if not company:
        return error("Company not found.", status=404)
    companies_col.update_one({"_id": company["_id"]}, {"$set": {"status": "approved"}})
    users_col.update_one({"_id": company["user_id"]}, {"$set": {"status": "active"}})
    return success("Company approved.")


@admin_routes.route("/companies/<company_id>/reject", methods=["PUT"])
@jwt_required()
@role_required("admin")
def reject_company(company_id):
    company = companies_col.find_one({"_id": to_object_id(company_id)})
    if not company:
        return error("Company not found.", status=404)
    companies_col.update_one({"_id": company["_id"]}, {"$set": {"status": "rejected"}})
    users_col.update_one({"_id": company["user_id"]}, {"$set": {"status": "rejected"}})
    return success("Company rejected.")


# ---------------------------------------------------------------------------
# Job management
# ---------------------------------------------------------------------------
@admin_routes.route("/jobs", methods=["GET"])
@jwt_required()
@role_required("admin")
def admin_list_jobs():
    jobs = list(jobs_col.find().sort("created_at", -1))
    enriched = []
    for j in jobs:
        company = companies_col.find_one({"_id": j["company_id"]})
        item = serialize_doc(j)
        item["company_name"] = company.get("company_name") if company else "Unknown"
        enriched.append(item)
    return success("Jobs fetched.", enriched)


@admin_routes.route("/jobs/<job_id>/approve", methods=["PUT"])
@jwt_required()
@role_required("admin")
def approve_job(job_id):
    job = jobs_col.find_one({"_id": to_object_id(job_id)})
    if not job:
        return error("Job not found.", status=404)
    jobs_col.update_one({"_id": job["_id"]}, {"$set": {"status": "open"}})
    return success("Job approved and published.")


@admin_routes.route("/jobs/<job_id>/reject", methods=["PUT"])
@jwt_required()
@role_required("admin")
def reject_job(job_id):
    job = jobs_col.find_one({"_id": to_object_id(job_id)})
    if not job:
        return error("Job not found.", status=404)
    jobs_col.update_one({"_id": job["_id"]}, {"$set": {"status": "rejected"}})
    return success("Job rejected.")


# ---------------------------------------------------------------------------
# Applications / Interviews / Placements overview
# ---------------------------------------------------------------------------
@admin_routes.route("/applications", methods=["GET"])
@jwt_required()
@role_required("admin")
def admin_list_applications():
    applications = list(applications_col.find().sort("created_at", -1))
    enriched = []
    for a in applications:
        student = students_col.find_one({"_id": a["student_id"]})
        job = jobs_col.find_one({"_id": a["job_id"]})
        user = users_col.find_one({"_id": student["user_id"]}) if student else None
        item = serialize_doc(a)
        item["student_name"] = user.get("name") if user else "Unknown"
        item["job_title"] = job.get("title") if job else "Unknown"
        enriched.append(item)
    return success("Applications fetched.", enriched)


@admin_routes.route("/interviews", methods=["GET"])
@jwt_required()
@role_required("admin")
def admin_list_interviews():
    interviews = list(interviews_col.find().sort("created_at", -1))
    return success("Interviews fetched.", serialize_doc(interviews))


@admin_routes.route("/placements", methods=["GET"])
@jwt_required()
@role_required("admin")
def admin_list_placements():
    placements = list(placements_col.find().sort("created_at", -1))
    return success("Placements fetched.", serialize_doc(placements))


# ---------------------------------------------------------------------------
# Reports (with basic filters)
# ---------------------------------------------------------------------------
@admin_routes.route("/reports/<report_type>", methods=["GET"])
@jwt_required()
@role_required("admin")
def generate_report(report_type):
    department = request.args.get("department")
    academic_year = request.args.get("academic_year")
    status_filter = request.args.get("status")

    if report_type == "students":
        query = {}
        if department:
            query["department"] = department
        if academic_year:
            query["academic_year"] = academic_year
        data = list(students_col.find(query))
    elif report_type == "companies":
        data = list(companies_col.find())
    elif report_type == "jobs":
        data = list(jobs_col.find())
    elif report_type == "applications":
        query = {"status": status_filter} if status_filter else {}
        data = list(applications_col.find(query))
    elif report_type == "interviews":
        data = list(interviews_col.find())
    elif report_type == "placements":
        query = {"placement_year": academic_year} if academic_year else {}
        data = list(placements_col.find(query))
    else:
        return error("Unknown report type.", status=404)

    return success(f"{report_type.title()} report generated.", serialize_doc(data))


# ---------------------------------------------------------------------------
# Analytics (for dashboard charts)
# ---------------------------------------------------------------------------
@admin_routes.route("/analytics", methods=["GET"])
@jwt_required()
@role_required("admin")
def analytics():
    total_students = students_col.count_documents({})
    placed_students = placements_col.count_documents({})
    unplaced_students = max(total_students - placed_students, 0)
    placement_pct = round((placed_students / total_students) * 100, 2) if total_students else 0

    # Department-wise placement
    dept_pipeline = [
        {"$lookup": {
            "from": "students", "localField": "student_id", "foreignField": "_id", "as": "student"
        }},
        {"$unwind": "$student"},
        {"$group": {"_id": "$student.department", "count": {"$sum": 1}}},
    ]
    dept_wise = list(placements_col.aggregate(dept_pipeline))
    dept_wise = [{"department": d["_id"] or "Unknown", "count": d["count"]} for d in dept_wise]

    # Company-wise placement
    company_pipeline = [
        {"$lookup": {
            "from": "companies", "localField": "company_id", "foreignField": "_id", "as": "company"
        }},
        {"$unwind": "$company"},
        {"$group": {"_id": "$company.company_name", "count": {"$sum": 1}}},
    ]
    company_wise = list(placements_col.aggregate(company_pipeline))
    company_wise = [{"company": c["_id"] or "Unknown", "count": c["count"]} for c in company_wise]

    # Applications per job
    apps_pipeline = [
        {"$group": {"_id": "$job_id", "count": {"$sum": 1}}},
    ]
    apps_per_job_raw = list(applications_col.aggregate(apps_pipeline))
    apps_per_job = []
    for row in apps_per_job_raw:
        job = jobs_col.find_one({"_id": row["_id"]})
        apps_per_job.append({"job_title": job.get("title") if job else "Unknown", "count": row["count"]})

    # Selection statistics (application status breakdown)
    status_pipeline = [{"$group": {"_id": "$status", "count": {"$sum": 1}}}]
    status_breakdown = [{"status": r["_id"], "count": r["count"]} for r in applications_col.aggregate(status_pipeline)]

    # Package stats
    packages = []
    for p in placements_col.find({}, {"package": 1}):
        try:
            packages.append(float(str(p.get("package", 0)).replace(",", "").split()[0]))
        except (ValueError, IndexError):
            continue
    avg_package = round(sum(packages) / len(packages), 2) if packages else 0
    highest_package = max(packages) if packages else 0

    return success("Analytics generated.", {
        "total_students": total_students,
        "placed_students": placed_students,
        "unplaced_students": unplaced_students,
        "placement_percentage": placement_pct,
        "department_wise_placement": dept_wise,
        "company_wise_placement": company_wise,
        "applications_per_job": apps_per_job,
        "selection_statistics": status_breakdown,
        "average_package": avg_package,
        "highest_package": highest_package,
    })
