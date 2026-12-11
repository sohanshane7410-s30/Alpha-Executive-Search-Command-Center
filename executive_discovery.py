
import streamlit as st
import database


def executive_discovery_page():

    st.title("EXECUTIVE DISCOVERY")
    st.caption("Executive identification and profile registration")

    st.markdown("---")

    with st.form("executive_discovery_form"):

        st.subheader("Executive Profile")

        name = st.text_input("Full Name")
        current_title = st.text_input("Current Title")
        organization = st.text_input("Organization")

        industry = st.selectbox(
            "Industry",
            [
                "Education",
                "EdTech",
                "Technology",
                "Healthcare",
                "Finance",
                "Consulting",
                "Other"
            ]
        )

        st.subheader("Leadership Experience")

        col1, col2 = st.columns(2)

        with col1:
            years_experience = st.number_input(
                "Years of Experience",
                min_value=0,
                max_value=60,
                value=0
            )

        with col2:
            team_size = st.number_input(
                "Largest Team Led",
                min_value=0,
                max_value=100000,
                value=0
            )

        st.subheader("Executive Intelligence")

        achievements = st.text_area("Leadership Achievements")
        technical_expertise = st.text_area("Technical Expertise")
        business_impact = st.text_area("Measurable Business Impact")

        submitted = st.form_submit_button(
            "REGISTER EXECUTIVE",
            use_container_width=True
        )

    if submitted:

        if not name.strip():
            st.error("Please enter the executive's name.")
            return

        try:
            database.add_executive({
                "name": name.strip(),
                "current_title": current_title.strip(),
                "organization": organization.strip(),
                "industry": industry,
                "years_experience": int(years_experience),
                "team_size": int(team_size),
                "achievements": achievements.strip(),
                "technical_expertise": technical_expertise.strip(),
                "business_impact": business_impact.strip(),
                "research_status": "New"
            })

            st.success("Executive registered successfully!")
            st.rerun()

        except Exception as error:
            st.error(f"Registration failed: {error}")
