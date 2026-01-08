from flask import Blueprint, request, jsonify
from model.user_model import (
    create_user,
    get_user_by_id,
    get_user_by_email,
    update_last_active
)

user_bp = Blueprint("user", __name__)

@user_bp.route("/create", methods=["POST"])
def create():
    data = request.json

    # Basic validation
    if not data or "username" not in data or "email" not in data:
        return jsonify({"error": "username and email required"}), 400

    # Optional: check if email already exists
    existing = get_user_by_email(data["email"])
    if existing:
        return jsonify({"error": "User already exists"}), 409

    user_id = create_user(
        username=data["username"],
        email=data["email"]
    )

    return jsonify({
        "user_id": user_id
    }), 201

@user_bp.route("/<user_id>", methods=["GET"])
def get_user(user_id):
    user = get_user_by_id(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    # Convert ObjectId → string
    user["_id"] = str(user["_id"])

    return jsonify(user)

@user_bp.route("/<user_id>/active", methods=["POST"])
def touch(user_id):
    update_last_active(user_id)
    return jsonify({"status": "updated"})

