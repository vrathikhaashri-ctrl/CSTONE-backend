import sqlite3
from config import DATABASE

def get_connection():
    return sqlite3.connect(DATABASE)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS batches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        batch_name TEXT,
        initial_co2 REAL,
        final_co2 REAL,
        co2_absorbed REAL,
        carbon_credits REAL,
        strength TEXT,
        status TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()