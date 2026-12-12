

import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st


# ==========================================
# DATABASE CONNECTION
# ==========================================

DB_PATH = Path("alpha_executive_search.db")

VERIFICATION_STATUSES = [
    "Not Checked",
    "Pending",
    "Verified",
    "Could Not Verify"
]

EVIDENCE_TYPES = [
    "Official Company Announcement",
    "Annual Report",
    "Published Interview",
    "Research Paper",
    "News Article",
    "Public Presentation",
    "Other"
]


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_verification_table():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS achievement_verification (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                executive_id INTEGER NOT NULL,

                achievement_title TEXT NOT NULL,

                achievement_description TEXT NOT NULL,

                claimed_business_impact TEXT,

                evidence_type TEXT,

                source_name TEXT,

                source_url TEXT,

                source_date TEXT,

                verification_status TEXT DEFAULT 'Not Checked',

                confidence_level TEXT DEFAULT 'Medium',

                verification_notes TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (executive_id)
                    REFERENCES executives(id)
                    ON DELETE CASCADE
            )
        """)


# ==========================================
# EXECUTIVE DATA
# ==========================================

def get_executive_records():

    with get_connection() as connection:

        return connection.execute("""
            SELECT id, name, current_title, organization
            FROM executives
            ORDER BY name ASC
        """).fetchall()


# ==========================================
# ADD ACHIEVEMENT
# ==========================================

def add_achievement(data):

    if not data.get("executive_id"):
        raise ValueError("Please select an executive.")

    if not data.get("achievement_title", "").strip():
        raise ValueError("Achievement title is required.")

    if not data.get("achievement_description", "").strip():
        raise ValueError("Achievement description is required.")

    if data.get("verification_status") not in VERIFICATION_STATUSES:
        raise ValueError("Invalid verification status.")

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO achievement_verification (
                executive_id,
                achievement_title,
                achievement_description,
                claimed_business_impact,
                evidence_type,
                source_name,
                source_url,
                source_date,
                verification_status,
                confidence_level,
                verification_notes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["executive_id"],
            data["achievement_title"].strip(),
            data["achievement_description"].strip(),
            data.get("claimed_business_impact", ""),
            data.get("evidence_type", ""),
            data.get("source_name", ""),
            data.get("source_url", ""),
            data.get("source_date", ""),
            data.get("verification_status", "Not Checked"),
            data.get("confidence_level", "Medium"),
            data.get("verification_notes", "")
        ))


# ==========================================
# GET ACHIEVEMENTS
# ==========================================

def get_achievements(executive_id=None):

    query = """
        SELECT
            a.id,
            a.executive_id,
            e.name,
            a.achievement_title,
            a.achievement_description,
            a.claimed_business_impact,
            a.evidence_type,
            a.source_name,
            a.source_url,
            a.source_date,
            a.verification_status,
            a.confidence_level,
            a.verification_notes,
            a.created_at
        FROM achievement_verification a
        JOIN executives e
            ON a.executive_id = e.id
    """

    params = ()

    if executive_id is not None:
        query += " WHERE a.executive_id = ?"
        params = (executive_id,)

    query += " ORDER BY a.id DESC"

    with get_connection() as connection:
        return connection.execute(query, params).fetchall()


# ==========================================
# UPDATE VERIFICATION
# ==========================================

def update_achievement_status(achievement_id, status, notes):

    if status not in VERIFICATION_STATUSES:
        raise ValueError("Invalid verification status.")

    with get_connection() as connection:

        connection.execute("""
            UPDATE achievement_verification
            SET
                verification_status = ?,
                verification_notes = ?
            WHERE id = ?
        """, (
            status,
            notes,
            achievement_id
        ))


# ==========================================
# EVIDENCE COMPLETENESS SCORE
# ==========================================

def calculate_evidence_score(record):

    score = 0

    # Achievement description
    if record[4] and record[4].strip():
        score += 25

    # Evidence type
    if record[6] and record[6].strip():
        score += 25

    # Source name
    if record[7] and record[7].strip():
        score += 25

    # Source URL
    if record[8] and record[8].strip():
        score += 25

    return score


# ==========================================
# MAIN PAGE
# ==========================================

def achievement_verification_page():

    initialize_verification_table()

    st.title("🏆 Achievement Verification Center")

    st.markdown("""
    ### Executive Achievement Intelligence

    Document executive achievements, record supporting evidence,
    assess documentation completeness, and track verification decisions.
    """)

    st.markdown("---")

    executives = get_executive_records()

    if not executives:

        st.warning(
            "No executives found. Add an executive through "
            "Executive Discovery before registering achievements."
        )

        return

    achievements = get_achievements()

    total = len(achievements)

    verified = sum(
        1 for row in achievements
        if row[10] == "Verified"
    )

    pending = sum(
        1 for row in achievements
        if row[10] == "Pending"
    )

    not_checked = sum(
        1 for row in achievements
        if row[10] == "Not Checked"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Achievements", total)
    col2.metric("Verified", verified)
    col3.metric("Pending", pending)
    col4.metric("Not Checked", not_checked)

    st.markdown("---")

    # ======================================
    # REGISTER ACHIEVEMENT
    # ======================================

    st.header("➕ Register New Achievement")

    executive_options = {
        f"{row[1]} | {row[2] or 'Title not provided'} | {row[3] or 'Organization not provided'}": row[0]
        for row in executives
    }

    with st.form("achievement_registration_form"):

        selected_executive = st.selectbox(
            "Select Executive",
            options=list(executive_options.keys())
        )

        achievement_title = st.text_input(
            "Achievement Title",
            placeholder="Example: Led organizational transformation"
        )

        achievement_description = st.text_area(
            "Achievement Description",
            placeholder="Describe what the executive accomplished...",
            height=120
        )

        claimed_business_impact = st.text_area(
            "Claimed Business Impact",
            placeholder="Describe the reported business results...",
            height=100
        )

        st.subheader("Evidence Information")

        evidence_type = st.selectbox(
            "Evidence Type",
            EVIDENCE_TYPES
        )

        source_name = st.text_input(
            "Source Name",
            placeholder="Example: Official company annual report"
        )

        source_url = st.text_input(
            "Source URL",
            placeholder="https://example.com/source"
        )

        source_date = st.text_input(
            "Source Publication Date",
            placeholder="YYYY-MM-DD or approximate date"
        )

        st.subheader("Verification Assessment")

        verification_status = st.selectbox(
            "Verification Status",
            VERIFICATION_STATUSES
        )

        confidence_level = st.selectbox(
            "Researcher Confidence",
            ["Low", "Medium", "High"],
            index=1
        )

        verification_notes = st.text_area(
            "Researcher Notes",
            placeholder="Record what was checked, limitations, and outstanding questions...",
            height=100
        )

        submitted = st.form_submit_button(
            "💾 Save Achievement",
            use_container_width=True
        )

        if submitted:

            try:

                add_achievement({
                    "executive_id": executive_options[selected_executive],
                    "achievement_title": achievement_title,
                    "achievement_description": achievement_description,
                    "claimed_business_impact": claimed_business_impact,
                    "evidence_type": evidence_type,
                    "source_name": source_name,
                    "source_url": source_url,
                    "source_date": source_date,
                    "verification_status": verification_status,
                    "confidence_level": confidence_level,
                    "verification_notes": verification_notes
                })

                st.success("Achievement saved successfully!")

                st.rerun()

            except Exception as e:

                st.error("Could not save achievement.")
                st.exception(e)

    # ======================================
    # ACHIEVEMENT FILTER
    # ======================================

    st.markdown("---")

    st.header("📋 Achievement Records")

    filter_options = {
        "All Executives": None
    }

    for row in executives:
        filter_options[f"{row[1]} (ID: {row[0]})"] = row[0]

    selected_filter = st.selectbox(
        "Filter by Executive",
        list(filter_options.keys()),
        key="achievement_filter"
    )

    filtered_records = get_achievements(
        filter_options[selected_filter]
    )

    if not filtered_records:

        st.info("No achievement records available yet.")

    else:

        display_data = []

        for row in filtered_records:

            display_data.append({
                "ID": row[0],
                "Executive": row[2],
                "Achievement": row[3],
                "Evidence Type": row[6],
                "Source": row[7],
                "Status": row[10],
                "Confidence": row[11],
                "Evidence Completeness": (
                    f"{calculate_evidence_score(row)}%"
                )
            })

        st.dataframe(
            pd.DataFrame(display_data),
            use_container_width=True,
            hide_index=True
        )

        # ==================================
        # INDIVIDUAL ACHIEVEMENT DETAILS
        # ==================================

        st.markdown("---")

        st.subheader("🔍 Achievement Details")

        selected_achievement = st.selectbox(
            "Select Achievement ID",
            [row[0] for row in filtered_records],
            key="achievement_details"
        )

        selected_record = next(
            row for row in filtered_records
            if row[0] == selected_achievement
        )

        st.markdown(f"### {selected_record[3]}")

        st.write("**Executive:**", selected_record[2])

        st.write(
            "**Achievement Description:**",
            selected_record[4]
        )

        st.write(
            "**Claimed Business Impact:**",
            selected_record[5] or "Not provided"
        )

        st.write(
            "**Evidence Type:**",
            selected_record[6] or "Not provided"
        )

        st.write(
            "**Source:**",
            selected_record[7] or "Not provided"
        )

        if selected_record[8]:
            st.markdown(
                f"[Open Evidence Source]({selected_record[8]})"
            )

        st.write(
            "**Publication Date:**",
            selected_record[9] or "Not provided"
        )

        st.write(
            "**Current Verification Status:**",
            selected_record[10]
        )

        st.write(
            "**Researcher Confidence:**",
            selected_record[11]
        )

        score = calculate_evidence_score(selected_record)

        st.write("**Evidence Documentation Completeness**")

        st.progress(score / 100)

        st.caption(
            f"{score}% documentation completeness. "
            "This is not a measure of whether the claim is true."
        )

        st.write(
            "**Previous Research Notes:**",
            selected_record[12] or "No notes recorded."
        )

        # ==================================
        # UPDATE VERIFICATION STATUS
        # ==================================

        st.markdown("---")

        st.subheader("Update Verification Decision")

        with st.form("update_achievement_form"):

            new_status = st.selectbox(
                "New Verification Status",
                VERIFICATION_STATUSES,
                index=VERIFICATION_STATUSES.index(
                    selected_record[10]
                )
            )

            new_notes = st.text_area(
                "Updated Verification Notes",
                value=selected_record[12] or "",
                height=120
            )

            update_button = st.form_submit_button(
                "Update Verification",
                use_container_width=True
            )

            if update_button:

                try:

                    update_achievement_status(
                        selected_achievement,
                        new_status,
                        new_notes
                    )

                    st.success(
                        "Verification record updated successfully."
                    )

                    st.rerun()

                except Exception as e:

                    st.error("Update failed.")
                    st.exception(e)

    # ======================================
    # FOOTER
    # ======================================

    st.markdown("---")

    st.caption(
        "Alpha Executive Search Command Center | "
        "Achievement Verification Intelligence"
    )
