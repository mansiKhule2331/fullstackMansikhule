"""Reusable input validators shared across routes."""
import re

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_valid_email(email: str) -> bool:
    return bool(email) and bool(EMAIL_REGEX.match(email))


def is_valid_password(password: str) -> bool:
    """At least 6 characters. Kept simple intentionally for an academic project."""
    return bool(password) and len(password) >= 6


def is_valid_cgpa(value) -> bool:
    try:
        v = float(value)
        return 0 <= v <= 10
    except (TypeError, ValueError):
        return False


def is_valid_percentage(value) -> bool:
    try:
        v = float(value)
        return 0 <= v <= 100
    except (TypeError, ValueError):
        return False


def require_fields(data: dict, fields: list):
    """Return list of missing/empty field names."""
    missing = []
    for f in fields:
        if data.get(f) in (None, "", []):
            missing.append(f)
    return missing


def allowed_file(filename: str, allowed_extensions: set) -> bool:
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in allowed_extensions
    )
