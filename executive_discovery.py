
import streamlit as st
import pandas as pd
import database


def executive_directory_page():

    st.title("EXECUTIVE DIRECTORY")
    st.caption("Search and examine executive intelligence profiles.")

    st.markdown("---")

    executives = database.get_executives()

    if not executives:
        st.info("No executives registered yet. Use Executive Discovery first.")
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

    st.subheader("Search Executive Database")

    search = st.text_input(
        "Search by name, title, or organization",
        placeholder="Enter search terms..."
    )

    industries = sorted(
        df["Industry"].fillna("").astype(str).unique().tolist()
    )

    industry_filter = st.selectbox(
        "Industry",
        ["All"] + industries
    )

    filtered = df.copy()

    if search.strip():
        mask = (
            filtered["Name"].fillna("").astype(str).str.contains(
                search, case=False, regex=False
            )
            |
            filtered["Current Title"].fillna("").astype(str).str.contains(
                search, case=False, regex=False
            )
            |
            filtered["Organization"].fillna("").astype(str).str.contains(
                search, case=False, regex=False
            )
        )
        filtered = filtered[mask]

    if industry_filter != "All":
        filtered = filtered[
            filtered["Industry"] == industry_filter
        ]

    col1, col2 = st.columns(2)
    col1.metric("Total Executives", len(df))
    col2.metric("Matching Profiles", len(filtered))

    st.markdown("---")
    st.subheader("Executive Search Results")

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

    st.markdown("---")
    st.subheader("Executive Profile Details")

    if filtered.empty:
        st.warning("No matching executive profiles found.")
        return

    options = {
        f"{row['Name']} — {row['Organization']} (ID {row['ID']})":
        row["ID"]
        for _, row in filtered.iterrows()
    }

    selected = st.selectbox(
        "Choose an executive",
        list(options.keys())
    )

    executive_id = options[selected]

    profile = filtered[
        filtered["ID"] == executive_id
    ].iloc[0]

    st.markdown(f"### {profile['Name']}")

    st.write(f"**Title:** {profile['Current Title']}")
    st.write(f"**Organization:** {profile['Organization']}")
    st.write(f"**Industry:** {profile['Industry']}")

    col1, col2 = st.columns(2)
    col1.metric("Years of Experience", profile["Experience"])
    col2.metric("Team Size", profile["Team Size"])

    st.subheader("Leadership Achievements")
    st.write(profile["Achievements"] or "Not recorded.")

    st.subheader("Technical Expertise")
    st.write(profile["Technical Expertise"] or "Not recorded.")

    st.subheader("Measurable Business Impact")
    st.write(profile["Business Impact"] or "Not recorded.")

    st.subheader("Research Status")
    st.write(profile["Research Status"])
