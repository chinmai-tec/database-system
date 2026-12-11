"""Run once to (re)create esports.db from schema.sql and data.sql."""
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

conn = sqlite3.connect(os.path.join(BASE_DIR, "esports.db"))
for name in ("schema.sql", "data.sql"):
    with open(os.path.join(BASE_DIR, name), encoding="utf-8") as f:
        conn.executescript(f.read())
conn.commit()
conn.close()
print("esports.db created with sample data.")
