from app.database.db import get_connection
from app.entity.admin import Admin

def get_admin(username):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM admin WHERE username = ?", (username,)
    ).fetchone()
    conn.close()
    if row is None:
        return None
    return Admin(id=row['id'], username=row['username'],
                 password=row['password'])