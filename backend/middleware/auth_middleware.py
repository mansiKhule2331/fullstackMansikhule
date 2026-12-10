"""
Role-based authorization decorators built on top of Flask-JWT-Extended.
Usage:

    @student_routes.route("/dashboard")
    @jwt_required()
    @role_required("student")
    def dashboard():
        ...
"""
from functools import wraps
from flask import jsonify
from flask_jwt_extended import get_jwt


def role_required(*allowed_roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            claims = get_jwt()
            role = claims.get("role")
            if role not in allowed_roles:
                return jsonify({
                    "success": False,
                    "message": f"Access denied. Requires role: {', '.join(allowed_roles)}"
                }), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator
