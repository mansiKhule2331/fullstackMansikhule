"""Generic helpers used across the backend."""
from datetime import datetime, timezone
from bson import ObjectId
from bson.errors import InvalidId
from flask import jsonify


def now_utc():
    return datetime.now(timezone.utc)


def to_object_id(id_str):
    """Safely convert a string to ObjectId. Returns None if invalid."""
    try:
        return ObjectId(id_str)
    except (InvalidId, TypeError):
        return None


def success(message="Operation successful", data=None, status=200):
    payload = {"success": True, "message": message}
    if data is not None:
        payload["data"] = data
    return jsonify(payload), status


def error(message="Something went wrong", status=400):
    return jsonify({"success": False, "message": message}), status


def serialize_doc(doc):
    """Recursively convert ObjectId and datetime fields to JSON-safe types."""
    if doc is None:
        return None
    if isinstance(doc, list):
        return [serialize_doc(d) for d in doc]
    if isinstance(doc, dict):
        out = {}
        for k, v in doc.items():
            if k == "password":
                continue  # never leak password hashes
            out[k] = serialize_doc(v)
        return out
    if isinstance(doc, ObjectId):
        return str(doc)
    if isinstance(doc, datetime):
        return doc.isoformat()
    return doc
