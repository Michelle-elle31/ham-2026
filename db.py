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
        SELECT
            callsign,
            frequency,
            last_seen
        FROM stations
        ORDER BY id DESC
        LIMIT 50
        """
    )

    rows = cur.fetchall()

    conn.close()

    return rows


def update_frequency(
    callsign,
    frequency
):
    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE stations
        SET frequency = ?
        WHERE callsign = ?
        """,
        (
            frequency,
            callsign
        )
    )

    conn.commit()
    conn.close()

def freq_to_band(freq):

    if freq is None:
        return "?"

    if 50.0 <= freq < 54.0:
        return "50MHz"

    if 144.0 <= freq < 146.0:
        return "144MHz"

    if 430.0 <= freq < 440.0:
        return "430MHz"

    return "Other"

