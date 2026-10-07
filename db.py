import sqlite3

DB = "data/contest.db"

def init_db():
    conn = sqlite3.connect(DB)

    with open("schema.sql", "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()

import sqlite3

DB = "data/contest.db"

def init_db():
    conn = sqlite3.connect(DB)

    with open("schema.sql", "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()


def add_station(callsign, heard_text):
    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO stations
        (callsign, heard_text)
        VALUES (?, ?)
        """,
        (callsign, heard_text)
    )

    conn.commit()
    conn.close()


def get_stations():
    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute(
        """
        SELECT callsign,last_seen
        FROM stations
        ORDER BY id DESC
        LIMIT 50
        """
    )

    rows = cur.fetchall()

    conn.close()

    return rows
