import sqlite3
import os

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect("database/market.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS stock_data (
    Date TEXT,
    Ticker TEXT,
    Open REAL,
    High REAL,
    Low REAL,
    Close REAL,
    Volume INTEGER
)
""")

conn.commit()
conn.close()

print("Database created successfully!")