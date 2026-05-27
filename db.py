import sqlite3

def init_db():
    conn = sqlite3.connect("chart_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS charts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            rank INTEGER,
            previous_rank INTEGER,
            track_name TEXT,
            artist TEXT,
            streams INTEGER,
            days_on_chart INTEGER,
            peak_rank INTEGER,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()
