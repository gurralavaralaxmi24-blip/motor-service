from flask import Blueprint, request, jsonify
from app.service.booking_service import create_booking as create_new_booking, get_bookings as list_bookings, delete_booking

booking_bp = Blueprint("booking", __name__)

@booking_bp.route("/bookings", methods=["POST"])
def create_booking():
    data = request.get_json()
    booking = create_new_booking(data)
    return jsonify(booking), 201

@booking_bp.route("/bookings", methods=["GET"])
def get_bookings():
    bookings = list_bookings()
    return jsonify(bookings), 200
def delete_booking(booking_id):
    from app.service.booking_service import delete_booking as remove_booking
    result = remove_booking(booking_id)
    return jsonify(result)