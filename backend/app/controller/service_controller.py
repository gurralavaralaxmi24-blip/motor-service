from flask import Blueprint, jsonify
from app.service.service_service import list_services

service_bp = Blueprint("service", __name__)

@service_bp.route("/services", methods=["GET"])
def get_services():
    services = list_services()
    return jsonify(services), 200