from app.database.db import get_connection
from app.entity.service import Service

def get_all_services():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM services").fetchall()
    conn.close()
    return [Service(id=row['id'], name=row['name'],
                    price=row['price']) for row in rows]