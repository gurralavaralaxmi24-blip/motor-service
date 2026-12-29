from flask import Blueprint, jsonify
from app.service.admin_service import list_bookings as get_dashboard_data

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/admin/dashboard", methods=["GET"])
def dashboard():
    data = get_dashboard_data()
    return jsonify(data), 200