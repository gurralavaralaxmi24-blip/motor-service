from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
app = Flask(__name__)
CORS(app)
def get_db():
    conn = sqlite3.connect('bookings.db')
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    conn = get_db()
    conn.execute('CREATE TABLE IF NOT EXISTS bookings (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, phone TEXT, service TEXT, problem TEXT, address TEXT, date TEXT, time TEXT, status TEXT DEFAULT "Pending")')
    for col in ['problem','address','date','time','status','service']:
        try:
            conn.execute(f'ALTER TABLE bookings ADD COLUMN {col} TEXT')
        except:
            pass
    conn.commit()
    conn.close()
init_db()
@app.route('/')
def home():
    return 'Motor Service Backend Running'
@app.route('/api/bookings', methods=['POST'])
def create_booking():
    data = request.get_json()
    conn = get_db()
    cur = conn.execute('INSERT INTO bookings (name, phone, service, problem, address, date, time) VALUES (?, ?, ?, ?, ?, ?, ?)', (data.get('name',''), data.get('phone',''), data.get('motorType', data.get('service','')), data.get('problem',''), data.get('address',''), data.get('date',''), data.get('time','')))
    conn.commit()
    bid = cur.lastrowid
    conn.close()
    return jsonify({'id': bid, 'message': 'Booking created'}), 201
@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    conn = get_db()
    rows = conn.execute('SELECT * FROM bookings ORDER BY id DESC').fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])
@app.route('/api/bookings/<int:bid>', methods=['PATCH'])
def update_booking(bid):
    data = request.get_json()
    conn = get_db()
    conn.execute('UPDATE bookings SET status=? WHERE id=?', (data.get('status','Pending'), bid))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Updated'})
@app.route('/api/bookings/<int:bid>', methods=['DELETE'])
def delete_booking(bid):
    conn = get_db()
    conn.execute('DELETE FROM bookings WHERE id=?', (bid,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Deleted'})
@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    data = request.get_json()
    if data.get('password') == 'admin123':
        return jsonify({'message': 'Login success'})
    return jsonify({'message': 'Wrong password'}), 401
if __name__ == '__main__':
    app.run(debug=True, port=5000)