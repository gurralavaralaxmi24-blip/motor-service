from flask import Blueprint
from app.controller import (booking_controller, admin_controller,
                            service_controller)

bp = Blueprint('api', __name__)

bp.route('/api/bookings', methods=['POST'])(
    booking_controller.create_booking)
bp.route('/api/bookings', methods=['GET'])(
    booking_controller.get_bookings)
bp.route('/api/bookings/<int:booking_id>', methods=['DELETE'])(
    booking_controller.delete_booking)
bp.route('/api/admin/login', methods=['POST'])(
    admin_controller.login)
bp.route('/api/services', methods=['GET'])(
    service_controller.get_services)