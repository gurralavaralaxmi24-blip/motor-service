from app.repository.booking_repository import get_all_bookings, delete_booking

def list_bookings():
    return get_all_bookings()

def remove_booking(booking_id):
    return delete_booking(booking_id)