from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def init_db():
    conn = sqlite3.connect('bookings.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS bookings
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
         name TEXT, phone TEXT, vehicle TEXT,
         service TEXT, date TEXT, message TEXT)''')
    conn.commit()
    conn.execute('''CREATE TABLE IF NOT EXISTS services
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
         name TEXT, price INTEGER)''')
    conn.execute('''CREATE TABLE IF NOT EXISTS admin
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
         username TEXT UNIQUE, password TEXT)''')
    conn.execute("INSERT OR IGNORE INTO admin (username, password) VALUES ('admin', 'Varam@8421') ")
    conn.execute("UPDATE admin SET password='Varam@8421' WHERE username='admin'")
    conn.execute("INSERT OR IGNORE INTO services (id, name, price) VALUES (1, 'General Service', 999)")
    conn.execute("INSERT OR IGNORE INTO services (id, name, price) VALUES (2, 'Oil Change', 499)")
    conn.commit()
    conn.close()

init_db()

@app.route('/api/bookings', methods=['POST'])
def add_booking():
    data = request.json
    conn = sqlite3.connect('bookings.db')
    conn.execute('INSERT INTO bookings (name, phone, vehicle, service, date, message) VALUES (?, ?, ?, ?, ?, ?)',
        (data['name'], data['phone'], data['vehicle'], data['service'], data['date'], data.get('message', '')))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Booking saved'})

@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    conn = sqlite3.connect('bookings.db')
    conn.row_factory = sqlite3.Row
    rows = conn.execute('SELECT * FROM bookings ORDER BY id DESC').fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.route('/api/bookings/<int:id>', methods=['DELETE'])
def delete_booking(id):
    conn = sqlite3.connect('bookings.db')
    conn.execute('DELETE FROM bookings WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Deleted'})

if __name__ == '__main__':
    app.run(port=5000, debug=True)