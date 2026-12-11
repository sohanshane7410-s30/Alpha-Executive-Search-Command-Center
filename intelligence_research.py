

import streamlit as st
import pandas as pd

from datetime import date

from database import (
    get_executives,
    add_research_note,
    get_research_notes,
    CONFIDENCE_LEVELS,
    VERIFICATION_STATUSES
)


def intelligence_research_page():

    st.title("EXECUTIVE INTELLIGENCE RESEARCH")
    st.caption(
        "Research workspace | Structured findings | Source-backed intelligence"
    )

    st.markdown("---")

    executives = get_executives()

    if not executives:
        st.warning(
            "No executives found. Add an executive through Executive Discovery first."
        )
        return

    executive_options = {
        f"{row[1]} — {row[2] or 'Title not provided'} — "
        f"{row[3] or 'Organization not provided'} (ID: {row[0]})": row[0]
        for row in executives
    }

    st.subheader("1. Select Executive")

    selected_label = st.selectbox(
        "Choose an executive to research",
        list(executive_options.keys())
    )

    executive_id = executive_options[selected_label]

    selected_executive = next(
        row for row in executives if row[0] == executive_id
    )

    st.info(
        f"Research subject: {selected_executive[1]} | "
        f"{selected_executive[2] or 'Title not provided'} | "
        f"{selected_executive[3] or 'Organization not provided'}"
    )

    st.markdown("---")

    st.subheader("2. Record Intelligence Finding")

    with st.form("intelligence_research_form"):

        research_area = st.selectbox(
            "Research category",
            [
                "Leadership Experience",
                "Career History",
                "Education and Credentials",
                "Technical Expertise",
                "Business Impact",
                "Organizational Transformation",
                "Strategic Achievements",
                "Publications and Thought Leadership",
                "Industry Reputation",
                "Other"
            ]
        )

        finding = st.text_area(
            "Research finding",
            placeholder=(
                "Describe the finding clearly. Include what happened, "
                "the executive's role, and any measurable outcome."
            ),
            height=160
        )

        source_name = st.text_input(
            "Source name",
            placeholder="Example: Company annual report"
        )

        source_url = st.text_input(
            "Source URL",
            placeholder="https://example.com/source"
        )

        source_date = st.date_input(
            "Source publication date",
            value=date.today()
        )

        col1, col2 = st.columns(2)

        with col1:
            confidence_level = st.selectbox(
                "Research confidence",
                CONFIDENCE_LEVELS
            )

        with col2:
            verification_status = st.selectbox(
                "Verification status",
                VERIFICATION_STATUSES
            )

        submitted = st.form_submit_button(
            "SAVE INTELLIGENCE FINDING",
            use_container_width=True
        )

        if submitted:

            if not finding.strip():
                st.error("Please enter a research finding.")

            elif source_url.strip() and not (
                source_url.strip().startswith("https://")
                or source_url.strip().startswith("http://")
            ):
                st.error("Enter a valid source URL beginning with http:// or https://.")

            else:
                try:
                    add_research_note({
                        "executive_id": executive_id,
                        "research_area": research_area,
                        "finding": finding.strip(),
                        "source_name": source_name.strip(),
                        "source_url": source_url.strip(),
                        "source_date": source_date.isoformat(),
                        "confidence_level": confidence_level,
                        "verification_status": verification_status
                    })

                    st.success("Intelligence finding saved successfully.")
                    st.rerun()

                except Exception as error:
                    st.error(f"Could not save finding: {error}")

    st.markdown("---")

    st.subheader("3. Executive Research Record")

    notes = get_research_notes(executive_id)

    if notes:

        df = pd.DataFrame(
            notes,
            columns=[
                "Record ID",
                "Executive ID",
                "Executive",
                "Research Category",
                "Finding",
                "Source Name",
                "Source URL",
                "Source Date",
                "Confidence",
                "Verification",
                "Created At"
            ]
        )

        st.metric("Research Findings Recorded", len(df))

        st.dataframe(
            df[
                [
                    "Research Category",
                    "Finding",
                    "Source Name",
                    "Source URL",
                    "Confidence",
                    "Verification"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        with st.expander("View complete research records"):
            for _, record in df.iterrows():

                st.markdown(f"**{record['Research Category']}**")

                st.write(record["Finding"])

                if record["Source Name"]:
                    st.caption(f"Source: {record['Source Name']}")

                if record["Source URL"]:
                    st.markdown(f"[Open source]({record['Source URL']})")

                st.caption(
                    f"Confidence: {record['Confidence']} | "
                    f"Verification: {record['Verification']} | "
                    f"Source date: {record['Source Date']}"
                )

                st.divider()

    else:
        st.info(
            "No research findings recorded for this executive yet. "
            "Use the form above to add the first finding."
        )
