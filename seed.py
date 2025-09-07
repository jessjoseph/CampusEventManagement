import sqlite3

# Connect to DB
conn = sqlite3.connect("events.db")
c = conn.cursor()

# Insert some students
students = [
    ("Alice", "alice@example.com"),
    ("Bob", "bob@example.com"),
    ("Charlie", "charlie@example.com"),
    ("David", "david@example.com"),
]
c.executemany("INSERT INTO students (name, email) VALUES (?, ?)", students)

# Insert some events
events = [
    ("Hackathon 2025", "Hackathon", "2025-09-15"),
    ("AI Workshop", "Workshop", "2025-09-20"),
    ("Tech Fest", "Fest", "2025-10-01"),
]
c.executemany("INSERT INTO events (name, type, date) VALUES (?, ?, ?)", events)

# Insert some registrations
registrations = [
    (1, 1),  # Alice → Hackathon
    (2, 1),  # Bob → Hackathon
    (3, 1),  # Charlie → Hackathon
    (1, 2),  # Alice → AI Workshop
    (2, 2),  # Bob → AI Workshop
    (4, 3),  # David → Tech Fest
]
c.executemany("INSERT INTO registrations (student_id, event_id) VALUES (?, ?)", registrations)

# Commit and close
conn.commit()
conn.close()

print("✅ Sample data inserted successfully!")
