
import streamlit as st
import pandas as pd

from database import get_executives


def executive_directory_page():

    st.title("EXECUTIVE DIRECTORY")
    st.caption(
        "Explore, search, and analyze registered executive profiles."
    )

    st.markdown("---")

    executives = get_executives()

    if not executives:
        st.warning(
            "No executive profiles found. "
            "Register an executive through Executive Discovery first."
        )
        return

    columns = [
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

    df = pd.DataFrame(executives, columns=columns)

    st.subheader("01 — Executive Intelligence Database")

    col1, col2 = st.columns(2)

    with col1:
        search = st.text_input(
            "Search executives",
            placeholder="Name, title, or organization"
        )

    with col2:
        industries = sorted(
            df["Industry"].fillna("").astype(str).unique().tolist()
        )

        selected_industry = st.selectbox(
            "Filter by industry",
            ["All"] + industries
        )

    filtered = df.copy()

    if search.strip():
        search_columns = [
            "Name",
            "Current Title",
            "Organization"
        ]

        mask = pd.Series(False, index=filtered.index)

        for column in search_columns:
            mask |= filtered[column].fillna("").astype(str).str.contains(
                search.strip(),
                case=False,
                regex=False
            )

        filtered = filtered[mask]

    if selected_industry != "All":
        filtered = filtered[
            filtered["Industry"].fillna("").astype(str)
            == selected_industry
        ]

    st.markdown("---")

    col1, col2 = st.columns(2)

    col1.metric("Total Executives", len(df))
    col2.metric("Matching Profiles", len(filtered))

    st.subheader("02 — Search Results")

    display_columns = [
        "ID",
        "Name",
        "Current Title",
        "Organization",
        "Industry",
        "Experience",
        "Research Status"
    ]

    st.dataframe(
        filtered[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader("03 — Executive Profile")

    if filtered.empty:
        st.info("No executives match your search.")
        return

    executive_options = {
        f"{row['Name']} — {row['Organization']} (ID: {row['ID']})":
        row["ID"]
        for _, row in filtered.iterrows()
    }

    selected_profile = st.selectbox(
        "Select an executive to inspect",
        list(executive_options.keys())
    )

    executive_id = executive_options[selected_profile]

    profile = filtered[
        filtered["ID"] == executive_id
    ].iloc[0]

    st.markdown(f"### {profile['Name']}")

    st.write(
        f"**Current Title:** {profile['Current Title'] or 'Not provided'}"
    )

    st.write(
        f"**Organization:** {profile['Organization'] or 'Not provided'}"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Industry",
        profile["Industry"] or "Not provided"
    )

    col2.metric(
        "Experience",
        f"{profile['Experience']} years"
    )

    col3.metric(
        "Team Size",
        profile["Team Size"]
    )

    st.markdown("---")

    st.subheader("Leadership Achievements")
    st.write(profile["Achievements"] or "No information recorded.")

    st.subheader("Technical Expertise")
    st.write(
        profile["Technical Expertise"] or "No information recorded."
    )

    st.subheader("Measurable Business Impact")
    st.write(profile["Business Impact"] or "No information recorded.")

    st.subheader("Research Status")
    st.write(profile["Research Status"])
