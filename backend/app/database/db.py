import sqlite3
from app.config.config import DATABASE, ADMIN_USERNAME, ADMIN_PASSWORD

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT, phone TEXT, vehicle TEXT,
            service TEXT, date TEXT, message TEXT
        );
        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY, name TEXT, price INTEGER
        );
        CREATE TABLE IF NOT EXISTS admin (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE, password TEXT
        );
    """)
    conn.execute(
        "INSERT OR IGNORE INTO admin (username, password) VALUES (?, ?)",
        (ADMIN_USERNAME, ADMIN_PASSWORD),
    )
    conn.execute(
        "UPDATE admin SET password = ? WHERE username = ?",
        (ADMIN_PASSWORD, ADMIN_USERNAME),
    )
    conn.commit()
    conn.close()