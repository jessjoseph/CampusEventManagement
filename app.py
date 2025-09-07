from flask import Flask, request, jsonify
import sqlite3



app = Flask(__name__)
DB_NAME = "events.db"

# ---------- Database Setup ----------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Create tables
    cur.execute('''
    CREATE TABLE IF NOT EXISTS events (
        event_id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_name TEXT NOT NULL,
        event_date TEXT,
        event_type TEXT
    )
    ''')

    cur.execute('''
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_name TEXT NOT NULL,
        email TEXT UNIQUE
    )
    ''')

    cur.execute('''
    CREATE TABLE IF NOT EXISTS registrations (
        reg_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        event_id INTEGER,
        FOREIGN KEY(student_id) REFERENCES students(student_id),
        FOREIGN KEY(event_id) REFERENCES events(event_id)
    )
    ''')

    conn.commit()
    conn.close()

# ---------- Routes ----------
@app.route('/')
def home():
    return "🎉 Student Event Management System is running!"

# Add Event
@app.route('/add_event', methods=['POST'])
def add_event():
    data = request.get_json()
    name = data.get("event_name")
    date = data.get("event_date")
    etype = data.get("event_type")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("INSERT INTO events (event_name, event_date, event_type) VALUES (?, ?, ?)",
                (name, date, etype))
    conn.commit()
    conn.close()
    return jsonify({"message": "Event added successfully!"})

# Add Student
@app.route('/add_student', methods=['POST'])
def add_student():
    data = request.get_json()
    name = data.get("student_name")
    email = data.get("email")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("INSERT INTO students (student_name, email) VALUES (?, ?)",
                (name, email))
    conn.commit()
    conn.close()
    return

# Report: Top 3 Most Active Students
@app.route('/report/top3', methods=['GET'])
def top3_students():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        SELECT s.student_id, s.student_name, COUNT(r.reg_id) as participation_count
        FROM students s
        JOIN registrations r ON s.student_id = r.student_id
        GROUP BY s.student_id
        ORDER BY participation_count DESC
        LIMIT 3
    """)
    rows = c.fetchall()
    conn.close()
    return jsonify(rows)

# Report: List of students registered for a specific event
@app.route('/report/event_students/<int:event_id>', methods=['GET'])
def event_students(event_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        SELECT s.student_id, s.student_name, s.email
        FROM students s
        JOIN registrations r ON s.student_id = r.student_id
        WHERE r.event_id = ?
    """, (event_id,))
    rows = c.fetchall()
    conn.close()
    return jsonify(rows)

# Report: List of events attended by a specific student
@app.route('/report/student_events/<int:student_id>', methods=['GET'])
def student_events(student_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        SELECT e.event_id, e.event_name, e.event_type, e.event_date
        FROM events e
        JOIN registrations r ON e.event_id = r.event_id
        WHERE r.student_id = ?
    """, (student_id,))
    rows = c.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == "__main__":
    init_db()  # <-- create tables if they don't exist
    app.run(debug=True)
