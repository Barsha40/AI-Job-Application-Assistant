import sqlite3
from database.db import DB_PATH

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
    SELECT id, created_at
    FROM ai_reports
    ORDER BY id DESC
""")

reports = cursor.fetchall()

print("Saved AI Reports:")

for report in reports:
    print(report)

conn.close()