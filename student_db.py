import sqlite3

conn = sqlite3.connect("database.db", check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll_no TEXT,
    maths INTEGER,
    science INTEGER,
    english INTEGER,
    total INTEGER,
    percentage REAL,
    grade TEXT
)
""")

conn.commit()