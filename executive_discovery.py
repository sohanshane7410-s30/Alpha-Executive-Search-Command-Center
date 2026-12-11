
import streamlit as st

from database import add_executive


def executive_discovery_page():

    st.title("EXECUTIVE DISCOVERY")
    st.caption(
        "Identify and register exceptional leadership talent "
        "for structured executive intelligence research."
    )

    st.markdown("---")

    st.subheader("01 — Executive Profile")

    with st.form("executive_discovery_form"):

        name = st.text_input(
            "Executive Full Name",
            placeholder="Enter full name"
        )

        current_title = st.text_input(
            "Current Professional Title",
            placeholder="Example: Chief Academic Officer"
        )

        organization = st.text_input(
            "Current Organization",
            placeholder="Example: FutureLearn Academy"
        )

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

        st.markdown("---")
        st.subheader("02 — Leadership Experience")

        col1, col2 = st.columns(2)

        with col1:
            years_experience = st.number_input(
                "Years of Professional Experience",
                min_value=0,
                max_value=60,
                value=0,
                step=1
            )

        with col2:
            team_size = st.number_input(
                "Largest Team Led",
                min_value=0,
                max_value=100000,
                value=0,
                step=1
            )

        st.markdown("---")
        st.subheader("03 — Executive Intelligence")

        achievements = st.text_area(
            "Major Leadership Achievements",
            placeholder=(
                "Describe significant leadership achievements, "
                "transformations, and measurable outcomes."
            ),
            height=130
        )

        technical_expertise = st.text_area(
            "Technical and Domain Expertise",
            placeholder=(
                "Example: AI, digital learning, product strategy, "
                "organizational transformation."
            ),
            height=100
        )

        business_impact = st.text_area(
            "Measurable Business Impact",
            placeholder=(
                "Describe documented business results, "
                "organizational improvements, or measurable outcomes."
            ),
            height=130
        )

        st.markdown("---")

        submitted = st.form_submit_button(
            "REGISTER EXECUTIVE",
            use_container_width=True
        )

        if submitted:

            if not name.strip():
                st.error("Executive name is required.")

            else:

                executive_data = {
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
                }

                try:
                    add_executive(executive_data)

                    st.success(
                        f"{name.strip()} has been registered successfully."
                    )

                    st.info(
                        "The executive is now available in the "
                        "Executive Directory and Research Workspace."
                    )

                except Exception as error:
                    st.error(
                        f"Unable to register executive: {error}"
                    )

    st.markdown("---")

    st.caption(
        "Research standard: Record factual information and distinguish "
        "documented achievements from unverified claims."
    )
