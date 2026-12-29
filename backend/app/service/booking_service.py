from dataclasses import asdict
from app.entity.booking import Booking
from app.repository import booking_repository as booking_repo

def create_booking(data):
    if not data.get('name') or not data.get('phone'):
        return None, 'Name and phone are required'
    booking = Booking(
        name=data.get('name'), phone=data.get('phone'),
        vehicle=data.get('vehicle'), service=data.get('service'),
        date=data.get('date'), message=data.get('message', ''),
    )
    booking_id = booking_repo.create_booking(booking)
    return booking_id, None

def get_bookings():
    return [asdict(b) for b in booking_repo.get_all_bookings()]

def delete_booking(booking_id):
    booking_repo.delete_booking(booking_id)