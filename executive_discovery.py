
import streamlit as st
from database import add_executive


def executive_discovery_page():

    st.title("🔎 EXECUTIVE DISCOVERY")
    st.caption("Identify and register exceptional leadership talent.")

    st.divider()

    with st.form("executive_registration"):

        st.subheader("Executive Identity")

        name = st.text_input("Executive Full Name")
        title = st.text_input("Current Job Title")
        organization = st.text_input("Current Organization")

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

        st.subheader("Leadership Intelligence")

        col1, col2 = st.columns(2)

        with col1:
            experience = st.number_input(
                "Years of Experience",
                min_value=0,
                max_value=60,
                value=0
            )

        with col2:
            team_size = st.number_input(
                "Team Size",
                min_value=0,
                max_value=100000,
                value=0
            )

        achievements = st.text_area(
            "Key Achievements",
            placeholder="Describe important accomplishments..."
        )

        expertise = st.text_area(
            "Technical Expertise",
            placeholder="Describe specialized knowledge..."
        )

        impact = st.text_area(
            "Measurable Business Impact",
            placeholder="Describe measurable results..."
        )

        submitted = st.form_submit_button(
            "REGISTER EXECUTIVE",
            use_container_width=True
        )

        if submitted:

            if not name.strip():
                st.error("Executive name is required.")

            else:
                data = (
                    name.strip(),
                    title.strip(),
                    organization.strip(),
                    industry,
                    experience,
                    team_size,
                    achievements.strip(),
                    expertise.strip(),
                    impact.strip(),
                    "New"
                )

                add_executive(data)

                st.success(
                    f"{name} successfully registered!"
                )

