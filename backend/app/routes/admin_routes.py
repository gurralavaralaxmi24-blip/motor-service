from flask import Blueprint
from app.controller import admin_controller

bp = Blueprint('admin', __name__)

bp.route('/api/admin/login', methods=['POST'])(
    admin_controller.login)