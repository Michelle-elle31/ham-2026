import sqlite3

conn = sqlite3.connect(
    "data/contest.db"
)

cur = conn.cursor()

cur.execute(
    """
    SELECT *
    FROM stations
    """
)

for row in cur.fetchall():
    print(row)

conn.close()
