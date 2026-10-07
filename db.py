import sqlite3

DB = "data/contest.db"

def init_db():
    conn = sqlite3.connect(DB)

    with open("schema.sql", "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()
