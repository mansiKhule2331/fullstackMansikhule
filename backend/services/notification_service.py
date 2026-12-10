"""
notification_service.py
-------------------------
Central place for creating notifications. Always writes an in-app
notification to MongoDB. If EMAIL_API_KEY / SMS_API_KEY are not configured,
email/SMS sending runs in "mock" mode (logged only) so the project runs
fully offline without any paid credentials.
"""
from config import Config
from db import notifications_col
from utils.helpers import now_utc, to_object_id


def send_email(to_email: str, subject: str, body: str):
    if Config.NOTIFICATION_MODE == "mock" or not Config.EMAIL_API_KEY:
        print(f"[MOCK EMAIL] To: {to_email} | Subject: {subject} | Body: {body}")
        return {"status": "mocked"}
    # Real integration point: plug in SendGrid / SES / SMTP here using Config.EMAIL_API_KEY
    print(f"[EMAIL] To: {to_email} | Subject: {subject}")
    return {"status": "sent"}


def send_sms(to_phone: str, message: str):
    if Config.NOTIFICATION_MODE == "mock" or not Config.SMS_API_KEY:
        print(f"[MOCK SMS] To: {to_phone} | Message: {message}")
        return {"status": "mocked"}
    # Real integration point: plug in Twilio / MSG91 here using Config.SMS_API_KEY
    print(f"[SMS] To: {to_phone} | Message: {message}")
    return {"status": "sent"}


def notify(user_id, title: str, message: str, category: str = "general",
           email: str = None, phone: str = None):
    """
    Creates an in-app notification and (optionally) fires mock/live email & SMS.
    category examples: job_posted, application_submitted, shortlisted, rejected,
                        interview_scheduled, interview_updated, selected, placement_confirmed
    """
    doc = {
        "user_id": to_object_id(user_id) if isinstance(user_id, str) else user_id,
        "title": title,
        "message": message,
        "category": category,
        "is_read": False,
        "created_at": now_utc(),
    }
    result = notifications_col.insert_one(doc)

    if email:
        send_email(email, title, message)
    if phone:
        send_sms(phone, message)

    return str(result.inserted_id)
