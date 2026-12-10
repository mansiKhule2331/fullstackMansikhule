"""Notification routes."""
from flask import Blueprint
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from db import notifications_col
from utils.helpers import success, error, serialize_doc, to_object_id

notification_routes = Blueprint("notification_routes", __name__)


@notification_routes.route("/<user_id>", methods=["GET"])
@jwt_required()
def get_notifications(user_id):
    claims = get_jwt()
    current_user_id = get_jwt_identity()
    if claims.get("role") != "admin" and current_user_id != user_id:
        return error("Access denied.", status=403)

    notifications = list(
        notifications_col.find({"user_id": to_object_id(user_id)}).sort("created_at", -1).limit(50)
    )
    return success("Notifications fetched.", serialize_doc(notifications))


@notification_routes.route("/<notification_id>/read", methods=["PUT"])
@jwt_required()
def mark_read(notification_id):
    notification = notifications_col.find_one({"_id": to_object_id(notification_id)})
    if not notification:
        return error("Notification not found.", status=404)
    notifications_col.update_one({"_id": notification["_id"]}, {"$set": {"is_read": True}})
    return success("Notification marked as read.")
