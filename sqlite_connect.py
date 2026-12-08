import sqlite3 as sq

con = sq.connect("student.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50),
    email VARCHAR(50),
    password TEXT,
    contact TEXT
)
""")

cur.execute(
    "INSERT INTO admin (name, email, password, contact) VALUES (?, ?, ?, ?)",
    ["shiv", "shiv@gmail.com", "123", "987645"]
)

con.commit()
con.close()