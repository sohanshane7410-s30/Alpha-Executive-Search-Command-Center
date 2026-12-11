
import streamlit as st
import pandas as pd

from database import get_executives


def executive_directory_page():

    st.title("EXECUTIVE INTELLIGENCE DIRECTORY")
    st.subheader("Search, discover and investigate leadership talent")

    st.divider()

    records = get_executives()

    if not records:
        st.warning("No executives found. Register executives using Executive Discovery.")
        return

    df = pd.DataFrame(
        records,
        columns=[
            "ID",
            "Name",
            "Current Title",
            "Organization",
            "Industry",
            "Experience",
            "Team Size",
            "Achievements",
            "Technical Expertise",
            "Business Impact",
            "Research Status"
        ]
    )

    # Search
    st.header("SEARCH EXECUTIVES")

    search = st.text_input(
        "Search by name, title or organization",
        placeholder="Enter executive name, job title or organization..."
    )

    # Filters
    st.subheader("INTELLIGENCE FILTERS")

    col1, col2, col3 = st.columns(3)

    industries = ["All"] + sorted(
        df["Industry"].dropna().astype(str).unique().tolist()
    )

    organizations = ["All"] + sorted(
        df["Organization"].dropna().astype(str).unique().tolist()
    )

    statuses = ["All"] + sorted(
        df["Research Status"].dropna().astype(str).unique().tolist()
    )

    with col1:
        selected_industry = st.selectbox(
            "Industry",
            industries
        )

    with col2:
        selected_organization = st.selectbox(
            "Organization",
            organizations
        )

    with col3:
        selected_status = st.selectbox(
            "Research Status",
            statuses
        )

    # Apply search
    filtered = df.copy()

    if search.strip():
        mask = (
            filtered["Name"].str.contains(
                search, case=False, na=False
            )
            | filtered["Current Title"].str.contains(
                search, case=False, na=False
            )
            | filtered["Organization"].str.contains(
                search, case=False, na=False
            )
        )
        filtered = filtered[mask]

    if selected_industry != "All":
        filtered = filtered[
            filtered["Industry"] == selected_industry
        ]

    if selected_organization != "All":
        filtered = filtered[
            filtered["Organization"] == selected_organization
        ]

    if selected_status != "All":
        filtered = filtered[
            filtered["Research Status"] == selected_status
        ]

    # Results
    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("TOTAL EXECUTIVES", len(df))

    with col2:
        st.metric("SEARCH RESULTS", len(filtered))

    st.header("EXECUTIVE RECORDS")

    if filtered.empty:
        st.warning("No matching executives found.")

    else:
        st.dataframe(
            filtered[
                [
                    "ID",
                    "Name",
                    "Current Title",
                    "Organization",
                    "Industry",
                    "Experience",
                    "Research Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.header("EXECUTIVE PROFILE DETAILS")

        selected_id = st.selectbox(
            "Select an executive",
            filtered["ID"].tolist(),
            format_func=lambda x: (
                f"{filtered.loc[filtered['ID'] == x, 'Name'].iloc[0]} "
                f"— ID {x}"
            )
        )

        executive = filtered[
            filtered["ID"] == selected_id
        ].iloc[0]

        st.subheader(executive["Name"])

        st.write(
            f"**Position:** {executive['Current Title']}"
        )

        st.write(
            f"**Organization:** {executive['Organization']}"
        )

        st.write(
            f"**Industry:** {executive['Industry']}"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "YEARS OF EXPERIENCE",
                executive["Experience"]
            )

        with col2:
            st.metric(
                "TEAM SIZE",
                executive["Team Size"]
            )

        st.subheader("KEY ACHIEVEMENTS")
        st.write(executive["Achievements"] or "Not provided")

        st.subheader("TECHNICAL EXPERTISE")
        st.write(
            executive["Technical Expertise"] or "Not provided"
        )

        st.subheader("MEASURABLE BUSINESS IMPACT")
        st.write(
            executive["Business Impact"] or "Not provided"
        )

        st.subheader("RESEARCH STATUS")
        st.info(executive["Research Status"])
