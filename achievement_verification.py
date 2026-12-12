
import sqlite3
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd
import streamlit as st


# ==========================================
# CONFIGURATION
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

CONFIDENCE_LEVELS = ["Low", "Medium", "High"]


# ==========================================
# DATABASE CONNECTION
# ==========================================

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
# SOURCE VALIDATION
# ==========================================

def validate_source_details(source_url, source_date):

    source_url = (source_url or "").strip()
    source_date = (source_date or "").strip()

    if source_url:
        try:
            parsed_url = urlparse(source_url)

            valid_url = (
                parsed_url.scheme in ("http", "https")
                and bool(parsed_url.netloc)
                and bool(parsed_url.hostname)
                and not any(c.isspace() for c in source_url)
            )

            if not valid_url:
                raise ValueError

        except ValueError:
            raise ValueError(
                "Source URL must be a valid HTTP or HTTPS link."
            )

    if source_date:
        try:
            parsed_date = datetime.strptime(source_date, "%Y-%m-%d")

            if parsed_date.strftime("%Y-%m-%d") != source_date:
                raise ValueError

        except ValueError:
            raise ValueError(
                "Publication date must be a valid date in YYYY-MM-DD format."
            )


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

    title = (data.get("achievement_title") or "").strip()
    description = (data.get("achievement_description") or "").strip()

    if not title:
        raise ValueError("Achievement title is required.")

    if not description:
        raise ValueError("Achievement description is required.")

    if data.get("verification_status") not in VERIFICATION_STATUSES:
        raise ValueError("Invalid verification status.")

    if data.get("confidence_level") not in CONFIDENCE_LEVELS:
        raise ValueError("Invalid confidence level.")

    source_url = (data.get("source_url") or "").strip()
    source_date = (data.get("source_date") or "").strip()

    validate_source_details(source_url, source_date)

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
            title,
            description,
            data.get("claimed_business_impact", ""),
            data.get("evidence_type", ""),
            data.get("source_name", ""),
            source_url,
            source_date,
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
        JOIN executives e ON a.executive_id = e.id
    """

    params = ()

    if executive_id is not None:
        query += " WHERE a.executive_id = ?"
        params = (executive_id,)

    query += " ORDER BY a.id DESC"

    with get_connection() as connection:
        return connection.execute(query, params).fetchall()


# ==========================================
# EDIT ACHIEVEMENT
# ==========================================

def update_achievement(data):

    achievement_id = data.get("achievement_id")

    if not achievement_id:
        raise ValueError("Achievement ID is required.")

    title = (data.get("achievement_title") or "").strip()
    description = (data.get("achievement_description") or "").strip()

    if not title:
        raise ValueError("Achievement title is required.")

    if not description:
        raise ValueError("Achievement description is required.")

    if data.get("confidence_level") not in CONFIDENCE_LEVELS:
        raise ValueError("Invalid confidence level.")

    source_url = (data.get("source_url") or "").strip()
    source_date = (data.get("source_date") or "").strip()

    validate_source_details(source_url, source_date)

    with get_connection() as connection:
        cursor = connection.execute("""
            UPDATE achievement_verification
            SET
                achievement_title = ?,
                achievement_description = ?,
                claimed_business_impact = ?,
                evidence_type = ?,
                source_name = ?,
                source_url = ?,
                source_date = ?,
                confidence_level = ?,
                verification_notes = ?
            WHERE id = ?
        """, (
            title,
            description,
            data.get("claimed_business_impact", ""),
            data.get("evidence_type", ""),
            data.get("source_name", ""),
            source_url,
            source_date,
            data["confidence_level"],
            data.get("verification_notes", ""),
            achievement_id
        ))

        if cursor.rowcount == 0:
            raise ValueError("Achievement record was not found.")


# ==========================================
# UPDATE VERIFICATION STATUS
# ==========================================

def update_achievement_status(achievement_id, status, notes):

    if status not in VERIFICATION_STATUSES:
        raise ValueError("Invalid verification status.")

    with get_connection() as connection:
        cursor = connection.execute("""
            UPDATE achievement_verification
            SET verification_status = ?,
                verification_notes = ?
            WHERE id = ?
        """, (status, notes, achievement_id))

        if cursor.rowcount == 0:
            raise ValueError("Achievement record was not found.")


# ==========================================
# DELETE ACHIEVEMENT
# ==========================================

def delete_achievement(achievement_id):

    if not achievement_id:
        raise ValueError("Please select an achievement.")

    with get_connection() as connection:
        cursor = connection.execute("""
            DELETE FROM achievement_verification
            WHERE id = ?
        """, (achievement_id,))

        if cursor.rowcount == 0:
            raise ValueError("Achievement record was not found.")

    return True


# ==========================================
# EVIDENCE COMPLETENESS SCORE
# ==========================================

def calculate_evidence_score(record):

    score = 0

    if record[4] and record[4].strip():
        score += 25

    if record[6] and record[6].strip():
        score += 25

    if record[7] and record[7].strip():
        score += 25

    if record[8] and record[8].strip():
        score += 25

    return score


# ==========================================
# EVIDENCE QUALITY ANALYTICS
# ==========================================

def evidence_quality_dashboard(achievements):

    st.divider()
    st.header("📊 Evidence Quality Analytics")

    if not achievements:
        st.info("No evidence records available for analysis.")
        return

    scores = [
        calculate_evidence_score(record)
        for record in achievements
    ]

    average_score = sum(scores) / len(scores)

    verified = sum(
        1 for record in achievements
        if record[10] == "Verified"
    )

    pending = sum(
        1 for record in achievements
        if record[10] == "Pending"
    )

    incomplete = sum(
        1 for score in scores if score < 75
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Average Completeness", f"{average_score:.1f}%")
    col2.metric("Verified Records", verified)
    col3.metric("Pending Records", pending)
    col4.metric("Incomplete Records", incomplete)

    st.subheader("Evidence Completeness by Achievement")

    chart_data = pd.DataFrame({
        "Achievement": [
            f"{record[3][:30]} (ID: {record[0]})"
            for record in achievements
        ],
        "Completeness": scores
    })

    st.bar_chart(
        chart_data.set_index("Achievement"),
        y="Completeness",
        y_label="Completeness (%)"
    )

    st.subheader("Verification Status Distribution")

    status_counts = pd.Series(
        [record[10] for record in achievements]
    ).value_counts()

    st.bar_chart(status_counts)

    st.subheader("Research Confidence Distribution")

    confidence_counts = pd.Series(
        [record[11] for record in achievements]
    ).value_counts()

    st.bar_chart(confidence_counts)

    st.subheader("Evidence Quality Breakdown")

    quality_records = []

    for record, score in zip(achievements, scores):
        quality_records.append({
            "Executive": record[2],
            "Achievement": record[3],
            "Evidence Completeness": f"{score}%",
            "Verification": record[10],
            "Confidence": record[11]
        })

    st.dataframe(
        pd.DataFrame(quality_records),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Completeness measures documentation coverage, "
        "not the truth or accuracy of an achievement claim. "
        "Verification requires independent assessment."
    )


# ==========================================
# EDITING INTERFACE
# ==========================================

def achievement_editing_interface(record):

    achievement_id = record[0]

    st.divider()
    st.subheader("✏️ Edit Existing Achievement")

    evidence_type = (
        record[6] if record[6] in EVIDENCE_TYPES else "Other"
    )

    confidence = (
        record[11] if record[11] in CONFIDENCE_LEVELS else "Medium"
    )

    with st.form(f"edit_achievement_{achievement_id}"):

        edit_title = st.text_input(
            "Achievement Title",
            value=record[3] or ""
        )

        edit_description = st.text_area(
            "Achievement Description",
            value=record[4] or "",
            height=120
        )

        edit_impact = st.text_area(
            "Claimed Business Impact",
            value=record[5] or "",
            height=100
        )

        st.markdown("#### Evidence Information")

        edit_evidence = st.selectbox(
            "Evidence Type",
            EVIDENCE_TYPES,
            index=EVIDENCE_TYPES.index(evidence_type)
        )

        edit_source_name = st.text_input(
            "Source Name",
            value=record[7] or ""
        )

        edit_source_url = st.text_input(
            "Source URL",
            value=record[8] or ""
        )

        edit_source_date = st.text_input(
            "Publication Date",
            value=record[9] or "",
            placeholder="YYYY-MM-DD"
        )

        st.markdown("#### Research Assessment")

        edit_confidence = st.selectbox(
            "Researcher Confidence",
            CONFIDENCE_LEVELS,
            index=CONFIDENCE_LEVELS.index(confidence)
        )

        edit_notes = st.text_area(
            "Researcher Notes",
            value=record[12] or "",
            height=120
        )

        submitted = st.form_submit_button(
            "💾 Save Achievement Changes",
            use_container_width=True
        )

        if submitted:
            try:
                update_achievement({
                    "achievement_id": achievement_id,
                    "achievement_title": edit_title,
                    "achievement_description": edit_description,
                    "claimed_business_impact": edit_impact,
                    "evidence_type": edit_evidence,
                    "source_name": edit_source_name,
                    "source_url": edit_source_url,
                    "source_date": edit_source_date,
                    "confidence_level": edit_confidence,
                    "verification_notes": edit_notes
                })

                st.success(
                    f"Achievement ID {achievement_id} updated successfully."
                )
                st.rerun()

            except ValueError as error:
                st.warning(str(error))

            except Exception as error:
                st.error("Could not update the achievement.")
                st.exception(error)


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

    st.divider()

    executives = get_executive_records()

    if not executives:
        st.warning(
            "No executives found. Add an executive through "
            "Executive Discovery before registering achievements."
        )
        return

    achievements = get_achievements()

    # ANALYTICS
    evidence_quality_dashboard(achievements)

    st.divider()

    # ======================================
    # REGISTER ACHIEVEMENT
    # ======================================

    st.header("➕ Register New Achievement")

    executive_options = {
        f"{row[1]} | {row[2] or 'Title not provided'} | "
        f"{row[3] or 'Organization not provided'}": row[0]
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
            height=120,
            placeholder="Describe what the executive accomplished..."
        )

        claimed_business_impact = st.text_area(
            "Claimed Business Impact",
            height=100
        )

        st.subheader("Evidence Information")

        evidence_type = st.selectbox(
            "Evidence Type",
            EVIDENCE_TYPES
        )

        source_name = st.text_input("Source Name")
        source_url = st.text_input(
            "Source URL",
            placeholder="https://example.com/source"
        )
        source_date = st.text_input(
            "Source Publication Date",
            placeholder="YYYY-MM-DD"
        )

        st.subheader("Verification Assessment")

        verification_status = st.selectbox(
            "Verification Status",
            VERIFICATION_STATUSES
        )

        confidence_level = st.selectbox(
            "Researcher Confidence",
            CONFIDENCE_LEVELS,
            index=1
        )

        verification_notes = st.text_area(
            "Researcher Notes",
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

            except ValueError as error:
                st.warning(str(error))

            except Exception as error:
                st.error("Could not save achievement.")
                st.exception(error)

    # ======================================
    # ACHIEVEMENT RECORDS
    # ======================================

    st.divider()
    st.header("📋 Achievement Records")

    filter_options = {"All Executives": None}

    for row in executives:
        filter_options[
            f"{row[1]} — {row[3] or 'Organization not provided'} "
            f"(ID: {row[0]})"
        ] = row[0]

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
                "Completeness": f"{calculate_evidence_score(row)}%"
            })

        st.dataframe(
            pd.DataFrame(display_data),
            use_container_width=True,
            hide_index=True
        )

        # ==================================
        # ACHIEVEMENT DETAILS
        # ==================================

        st.divider()
        st.subheader("🔍 Achievement Details")

        record_options = {
            f"{row[3]} (ID: {row[0]})": row[0]
            for row in filtered_records
        }

        selected_label = st.selectbox(
            "Select Achievement",
            list(record_options.keys()),
            key="achievement_details"
        )

        selected_id = record_options[selected_label]

        selected_record = next(
            row for row in filtered_records
            if row[0] == selected_id
        )

        st.markdown(f"### {selected_record[3]}")

        st.write("**Achievement ID:**", selected_record[0])
        st.write("**Executive:**", selected_record[2])
        st.write("**Description:**", selected_record[4])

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
            "This does not prove the achievement claim is true."
        )

        st.write(
            "**Previous Research Notes:**",
            selected_record[12] or "No notes recorded."
        )

        # EDIT ACHIEVEMENT
        achievement_editing_interface(selected_record)

        # ==================================
        # UPDATE VERIFICATION
        # ==================================

        st.divider()
        st.subheader("Update Verification Decision")

        with st.form(f"update_verification_{selected_id}"):

            current_status = selected_record[10]

            new_status = st.selectbox(
                "New Verification Status",
                VERIFICATION_STATUSES,
                index=(
                    VERIFICATION_STATUSES.index(current_status)
                    if current_status in VERIFICATION_STATUSES else 0
                )
            )

            new_notes = st.text_area(
                "Verification Notes",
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
                        selected_id,
                        new_status,
                        new_notes
                    )

                    st.success(
                        "Verification record updated successfully."
                    )
                    st.rerun()

                except ValueError as error:
                    st.warning(str(error))

                except Exception as error:
                    st.error("Verification update failed.")
                    st.exception(error)

        # ==================================
        # SAFE ACHIEVEMENT DELETION
        # ==================================

        st.divider()
        st.subheader("🗑️ Delete Achievement")

        st.warning(
            "This permanently deletes the selected achievement record. "
            "It does not delete the executive profile."
        )

        st.write(f"**Selected record:** {selected_record[3]}")
        st.write(f"**Executive:** {selected_record[2]}")
        st.write(f"**Achievement ID:** {selected_id}")

        confirm_delete = st.checkbox(
            "I understand this action is permanent and want to delete this achievement.",
            key=f"confirm_delete_achievement_{selected_id}"
        )

        if st.button(
            "🗑️ Permanently Delete This Achievement",
            type="primary",
            disabled=not confirm_delete,
            key=f"delete_achievement_button_{selected_id}"
        ):
            try:
                delete_achievement(selected_id)

                st.success(
                    f"Achievement ID {selected_id} was deleted successfully."
                )

                st.rerun()

            except ValueError as error:
                st.warning(str(error))

            except Exception as error:
                st.error("Could not delete the achievement.")
                st.exception(error)

    # ======================================
    # FOOTER
    # ======================================

    st.divider()

    st.caption(
        "Alpha Executive Search Command Center | "
        "Achievement Verification Intelligence"
    )
