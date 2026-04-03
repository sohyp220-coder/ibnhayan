from flask import Flask, request, jsonify 
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "DB.db")

def init_db():
    db = sqlite3.connect(DB_PATH)
    cursor = db.cursor() 
    cursor.execute('CREATE TABLE IF NOT EXISTS students (name TEXT, phone TEXT, degree TEXT, notes TEXT)')
    db.commit()
    db.close()

init_db()


def run_query(query, args=()):
    db = sqlite3.connect(DB_PATH)
    cursor = db.cursor()
    cursor.execute(query, args)
    res = cursor.fetchall()
    db.commit()
    db.close()
    return res


@app.route('/') 
def test():
    return 'Server is running'


@app.route('/put_student', methods=['POST']) 
def put():
    data = request.json
    run_query('INSERT INTO students (name, phone) VALUES (?, ?)', (data['name'], data['phone']))
    return jsonify({"status": "success"}), 201


@app.route('/get_student', methods=['GET'])
def get():
    phone = request.args.get('phone')
    student = run_query('SELECT * FROM students WHERE phone = ?', (phone,))
    if student:
        return jsonify({"data": student[0]})
    return jsonify({"error": "Not Found"}), 404


@app.route('/update_student', methods=['PUT'])
def update():
    data = request.json
    run_query('UPDATE students SET name=?, degree=?, notes=? WHERE phone=?', 
              (data['name'], data['degree'], data['notes'], data['phone']))
    return jsonify({"status": "updated"})


@app.route('/delete_student', methods=['DELETE'])
def delete():
    phone = request.args.get('phone')
    run_query('DELETE FROM students WHERE phone = ?', (phone,))
    return jsonify({"status": "deleted"})


if __name__ == "__main__":
    app.run(debug=True)
