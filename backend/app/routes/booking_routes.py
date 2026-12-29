from flask import Blueprint
from app.controller import booking_controller

bp = Blueprint('booking', __name__)

bp.route('/api/bookings', methods=['POST'])(
    booking_controller.create_booking)
bp.route('/api/bookings', methods=['GET'])(
    booking_controller.get_bookings)
bp.route('/api/bookings/<int:booking_id>', methods=['DELETE'])(
    booking_controller.delete_booking)