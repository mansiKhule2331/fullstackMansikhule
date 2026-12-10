"""
AI-Powered Student Placement Management Portal — Flask backend entrypoint.
Run with: python app.py
"""
from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import Config
from db import init_indexes

# Blueprints
from routes.auth_routes import auth_routes
from routes.student_routes import student_routes
from routes.recruiter_routes import recruiter_routes
from routes.admin_routes import admin_routes
from routes.job_routes import job_routes
from routes.application_routes import application_routes
from routes.resume_routes import resume_routes
from routes.interview_routes import interview_routes
from routes.placement_routes import placement_routes
from routes.notification_routes import notification_routes
from routes.ai_routes import ai_routes


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, resources={r"/api/*": {"origins": Config.FRONTEND_URL}}, supports_credentials=True)
    JWTManager(app)

    try:
        init_indexes()
    except Exception as exc:
        print(f"[WARN] Could not initialize MongoDB indexes at startup: {exc}")
        print("[WARN] Make sure MongoDB is running and MONGO_URI in .env is correct.")

    app.register_blueprint(auth_routes, url_prefix="/api/auth")
    app.register_blueprint(student_routes, url_prefix="/api/students")
    app.register_blueprint(recruiter_routes, url_prefix="/api/companies")
    app.register_blueprint(admin_routes, url_prefix="/api/admin")
    app.register_blueprint(job_routes, url_prefix="/api/jobs")
    app.register_blueprint(application_routes, url_prefix="/api/applications")
    app.register_blueprint(resume_routes, url_prefix="/api/resume")
    app.register_blueprint(interview_routes, url_prefix="/api/interviews")
    app.register_blueprint(placement_routes, url_prefix="/api/placements")
    app.register_blueprint(notification_routes, url_prefix="/api/notifications")
    app.register_blueprint(ai_routes, url_prefix="/api/ai")

    @app.route("/api/health", methods=["GET"])
    def health_check():
        return jsonify({"success": True, "message": "AI Placement Portal API is running."})

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"success": False, "message": "Resource not found."}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"success": False, "message": "Internal server error."}), 500

    @app.errorhandler(413)
    def too_large(e):
        return jsonify({"success": False, "message": "Uploaded file is too large. Max size is 5MB."}), 413

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=Config.DEBUG)
