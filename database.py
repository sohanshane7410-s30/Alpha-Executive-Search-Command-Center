
import sqlite3
from pathlib import Path

DB_PATH = Path("alpha_executive_search.db")

RESEARCH_STATUSES = [
    "New",
    "Researching",
    "Verification Pending",
    "Verified",
    "Shortlisted",
    "Archived"
]

CONFIDENCE_LEVELS = [
    "Low",
    "Medium",
    "High"
]

VERIFICATION_STATUSES = [
    "Not Checked",
    "Pending",
    "Verified",
    "Could Not Verify"
]


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():

    with get_connection() as connection:

        connection.execute("""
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
                research_status TEXT DEFAULT 'New',
                confidence_level TEXT DEFAULT 'Medium'
            )
        """)

        # Safely upgrade existing databases.
        existing_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(executives)"
            ).fetchall()
        }

        if "research_status" not in existing_columns:
            connection.execute("""
                ALTER TABLE executives
                ADD COLUMN research_status TEXT DEFAULT 'New'
            """)

        if "confidence_level" not in existing_columns:
            connection.execute("""
                ALTER TABLE executives
                ADD COLUMN confidence_level TEXT DEFAULT 'Medium'
            """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS research_notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                executive_id INTEGER NOT NULL,
                research_area TEXT NOT NULL,
                finding TEXT NOT NULL,
                source_name TEXT,
                source_url TEXT,
                source_date TEXT,
                confidence_level TEXT DEFAULT 'Medium',
                verification_status TEXT DEFAULT 'Not Checked',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (executive_id)
                    REFERENCES executives(id)
                    ON DELETE CASCADE
            )
        """)


def add_executive(data):

    research_status = data.get("research_status", "New")
    confidence_level = data.get("confidence_level", "Medium")

    if research_status not in RESEARCH_STATUSES:
        raise ValueError("Invalid research status.")

    if confidence_level not in CONFIDENCE_LEVELS:
        raise ValueError("Invalid confidence level.")

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO executives (
                name,
                current_title,
                organization,
                industry,
                years_experience,
                team_size,
                achievements,
                technical_expertise,
                business_impact,
                research_status,
                confidence_level
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["name"],
            data.get("current_title", ""),
            data.get("organization", ""),
            data.get("industry", ""),
            data.get("years_experience", 0),
            data.get("team_size", 0),
            data.get("achievements", ""),
            data.get("technical_expertise", ""),
            data.get("business_impact", ""),
            research_status,
            confidence_level
        ))

        return cursor.lastrowid


def get_executives():

    with get_connection() as connection:

        cursor = connection.execute("""
            SELECT *
            FROM executives
            ORDER BY id DESC
        """)

        return cursor.fetchall()


def get_executive_by_id(executive_id):

    with get_connection() as connection:

        cursor = connection.execute("""
            SELECT *
            FROM executives
            WHERE id = ?
        """, (executive_id,))

        return cursor.fetchone()


def update_research_status(executive_id, status):

    if status not in RESEARCH_STATUSES:
        raise ValueError("Invalid research status.")

    with get_connection() as connection:

        connection.execute("""
            UPDATE executives
            SET research_status = ?
            WHERE id = ?
        """, (status, executive_id))


def update_executive_research_details(
    executive_id,
    research_status,
    confidence_level
):

    if research_status not in RESEARCH_STATUSES:
        raise ValueError("Invalid research status.")

    if confidence_level not in CONFIDENCE_LEVELS:
        raise ValueError("Invalid confidence level.")

    with get_connection() as connection:

        connection.execute("""
            UPDATE executives
            SET research_status = ?,
                confidence_level = ?
            WHERE id = ?
        """, (
            research_status,
            confidence_level,
            executive_id
        ))


def add_research_note(data):

    if not data.get("executive_id"):
        raise ValueError("An executive must be selected.")

    if not data.get("research_area") or not data.get("finding"):
        raise ValueError(
            "Research area and finding are required."
        )

    if data.get(
        "confidence_level", "Medium"
    ) not in CONFIDENCE_LEVELS:
        raise ValueError("Invalid confidence level.")

    if data.get(
        "verification_status", "Not Checked"
    ) not in VERIFICATION_STATUSES:
        raise ValueError("Invalid verification status.")

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO research_notes (
                executive_id,
                research_area,
                finding,
                source_name,
                source_url,
                source_date,
                confidence_level,
                verification_status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["executive_id"],
            data["research_area"],
            data["finding"],
            data.get("source_name", ""),
            data.get("source_url", ""),
            data.get("source_date", ""),
            data.get("confidence_level", "Medium"),
            data.get("verification_status", "Not Checked")
        ))


def get_research_notes(executive_id=None):

    with get_connection() as connection:

        query = """
            SELECT
                research_notes.id,
                research_notes.executive_id,
                executives.name,
                research_notes.research_area,
                research_notes.finding,
                research_notes.source_name,
                research_notes.source_url,
                research_notes.source_date,
                research_notes.confidence_level,
                research_notes.verification_status,
                research_notes.created_at
            FROM research_notes
            JOIN executives
                ON research_notes.executive_id = executives.id
        """

        if executive_id is not None:

            query += """
                WHERE research_notes.executive_id = ?
            """

            cursor = connection.execute(
                query + " ORDER BY research_notes.id DESC",
                (executive_id,)
            )

        else:

            cursor = connection.execute(
                query + " ORDER BY research_notes.id DESC"
            )

        return cursor.fetchall()
