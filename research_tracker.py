

import streamlit as st
import pandas as pd

from database import (
    get_executives,
    update_research_status,
    RESEARCH_STATUSES
)


def research_tracker_page():

    st.title("EXECUTIVE RESEARCH TRACKER")
    st.subheader("Monitor investigation progress and candidate status")

    st.divider()

    records = get_executives()

    if not records:
        st.warning("No executive records available.")
        return

    df = pd.DataFrame(
        records,
        columns=[
            "ID", "Name", "Current Title", "Organization",
            "Industry", "Experience", "Team Size",
            "Achievements", "Technical Expertise",
            "Business Impact", "Research Status"
        ]
    )

    st.header("RESEARCH PIPELINE")

    status_counts = df["Research Status"].value_counts()

    cols = st.columns(3)

    for i, status in enumerate(RESEARCH_STATUSES):
        with cols[i % 3]:
            st.metric(
                status.upper(),
                int(status_counts.get(status, 0))
            )

    st.divider()

    st.header("UPDATE EXECUTIVE STATUS")

    executive_ids = df["ID"].tolist()

    selected_id = st.selectbox(
        "Select Executive",
        executive_ids,
        format_func=lambda x: (
            f"{df.loc[df['ID'] == x, 'Name'].iloc[0]} "
            f"(ID: {x})"
        )
    )

    executive = df[df["ID"] == selected_id].iloc[0]

    st.info(
        f"Current status: {executive['Research Status']}"
    )

    new_status = st.selectbox(
        "Choose New Research Status",
        RESEARCH_STATUSES,
        index=RESEARCH_STATUSES.index(
            executive["Research Status"]
        ) if executive["Research Status"] in RESEARCH_STATUSES else 0
    )

    if st.button(
        "UPDATE RESEARCH STATUS",
        use_container_width=True
    ):

        if update_research_status(selected_id, new_status):
            st.success(
                f"{executive['Name']}'s status updated to {new_status}."
            )
            st.rerun()
        else:
            st.error("Unable to update executive status.")

    st.divider()

    st.header("COMPLETE RESEARCH PIPELINE")

    st.dataframe(
        df[
            [
                "ID",
                "Name",
                "Current Title",
                "Organization",
                "Research Status"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )
