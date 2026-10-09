import sqlite3
from db import freq_to_band

conn = sqlite3.connect("data/contest.db")

cur = conn.cursor()

cur.execute("""
SELECT callsign, frequency
FROM stations
""")

for callsign, freq in cur.fetchall():

    print(
        callsign,
        freq,
        freq_to_band(freq)
    )

conn.close()
