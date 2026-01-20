import sqlite3

conn = sqlite3.connect("data.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT,
    nilai INTEGER
)
""")

cur.execute("INSERT INTO items (nama, nilai) VALUES ('Data A', 10)")
cur.execute("INSERT INTO items (nama, nilai) VALUES ('Data B', 20)")

conn.commit()
conn.close()
