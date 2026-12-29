from flask import Blueprint
from app.controller import auth_controller

admin_bp = Blueprint("admin", __name__)

admin_bp.route("/login", methods=["POST"])(auth_controller.admin_login)
