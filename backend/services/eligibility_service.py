"""
eligibility_service.py
------------------------
Rule-based eligibility check comparing a student's academic profile against
a job's stated requirements (CGPA, percentages, backlogs, department, skills).
"""


def _safe_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def check_eligibility(student: dict, job: dict) -> dict:
    """
    Returns {"eligible": bool, "reason": str, "failed_criteria": [str, ...]}
    """
    reasons = []

    min_cgpa = job.get("minimum_cgpa")
    if min_cgpa not in (None, ""):
        student_cgpa = _safe_float(student.get("cgpa"))
        if student_cgpa < _safe_float(min_cgpa):
            reasons.append(
                f"Minimum CGPA required: {min_cgpa}. Your CGPA: {student.get('cgpa', 'N/A')}"
            )

    min_tenth = job.get("minimum_tenth")
    if min_tenth not in (None, ""):
        if _safe_float(student.get("tenth_percentage")) < _safe_float(min_tenth):
            reasons.append(
                f"Minimum 10th percentage required: {min_tenth}%. "
                f"Yours: {student.get('tenth_percentage', 'N/A')}%"
            )

    min_twelfth = job.get("minimum_twelfth")
    if min_twelfth not in (None, ""):
        if _safe_float(student.get("twelfth_percentage")) < _safe_float(min_twelfth):
            reasons.append(
                f"Minimum 12th percentage required: {min_twelfth}%. "
                f"Yours: {student.get('twelfth_percentage', 'N/A')}%"
            )

    backlog_allowed = job.get("backlog_allowed")
    if backlog_allowed not in (None, ""):
        student_backlogs = int(_safe_float(student.get("backlogs", 0)))
        if student_backlogs > int(_safe_float(backlog_allowed)):
            reasons.append(
                f"Maximum backlogs allowed: {backlog_allowed}. Yours: {student_backlogs}"
            )

    required_dept = job.get("eligible_departments")
    if required_dept:
        allowed = [d.strip().lower() for d in required_dept]
        if student.get("department", "").strip().lower() not in allowed:
            reasons.append(
                f"This job is open to departments: {', '.join(required_dept)}. "
                f"Yours: {student.get('department', 'N/A')}"
            )

    eligible = len(reasons) == 0
    reason_text = "Eligible" if eligible else " | ".join(reasons)

    return {
        "eligible": eligible,
        "reason": reason_text,
        "failed_criteria": reasons,
    }
