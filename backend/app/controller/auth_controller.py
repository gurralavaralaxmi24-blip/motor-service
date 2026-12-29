from flask import Blueprint, request, jsonify
from app.service.auth_service import login_admin

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/admin/login", methods=["POST"])
def admin_login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    admin = login_admin(username, password)

    if not admin:
        return jsonify({"message": "Invalid username or password"}), 401

    return jsonify({"message": "Login successful"}), 200