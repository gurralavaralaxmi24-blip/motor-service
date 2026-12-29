from app.database.db import get_connection
from app.entity.booking import Booking

def create_booking(booking):
    conn = get_connection()
    cursor = conn.execute(
        """INSERT INTO bookings (name, phone, vehicle, service, date, message)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (booking.name, booking.phone, booking.vehicle,
         booking.service, booking.date, booking.message),
    )
    conn.commit()
    booking_id = cursor.lastrowid
    conn.close()
    return booking_id

def get_all_bookings():
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM bookings ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return [Booking.from_row(row) for row in rows]

def delete_booking(booking_id):
    conn = get_connection()
    conn.execute("DELETE FROM bookings WHERE id = ?", (booking_id,))
    conn.commit()
    conn.close()