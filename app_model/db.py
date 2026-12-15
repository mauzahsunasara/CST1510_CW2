"""
db.py - Week 10: how the rest of the project connects to the database.
"""


import sqlite3
from pathlib import Path

from app_model.records import load_csv

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


def connect_database(path=DB_PATH):
    """Open the database and create the records table from raw.csv if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(path)

    cur = conn.cursor()
    cur.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table' AND name='records'
    """)

    records_table_exists = cur.fetchone()

    if records_table_exists is None:
        csv_file = path.parent / "raw.csv"

        if csv_file.exists():
            load_csv(conn, csv_file)

    return conn
