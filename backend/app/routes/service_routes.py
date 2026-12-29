from flask import Blueprint
from app.controller import service_controller

bp = Blueprint('service', __name__)

bp.route('/api/services', methods=['GET'])(
    service_controller.get_services)