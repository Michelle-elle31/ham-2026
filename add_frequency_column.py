import sqlite3

conn = sqlite3.connect("data/contest.db")

try:
    conn.execute(
        """
        ALTER TABLE stations
        ADD COLUMN frequency REAL
        """
    )

    print("frequency column added")

except Exception as e:

    print(e)

conn.commit()
conn.close()
