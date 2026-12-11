
import sqlite3
from pathlib import Path

DB_PATH = Path("alpha_executive_search.db")


def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS executives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            current_title TEXT,
            organization TEXT,
            industry TEXT,
            years_experience INTEGER,
            team_size INTEGER,
            achievements TEXT,
            technical_expertise TEXT,
            business_impact TEXT,
            research_status TEXT DEFAULT 'New'
        )
    """)

    conn.commit()
    conn.close()


def add_executive(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO executives (
            name, current_title, organization, industry,
            years_experience, team_size, achievements,
            technical_expertise, business_impact, research_status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()


def get_executives():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM executives ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()
    return records

