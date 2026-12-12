
import streamlit as st
import database


def executive_discovery_page():

    st.title("Executive Discovery")
    st.subheader("Executive Intelligence Registration")

    st.markdown("""
    <style>
    [data-testid="stTextArea"] textarea,
    [data-testid="stTextInput"] input {
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        background-color: #FFFFFF !important;
        caret-color: #111827 !important;
        font-size: 15px !important;
    }

    [data-testid="stTextArea"] textarea::placeholder,
    [data-testid="stTextInput"] input::placeholder {
        color: #64748B !important;
        -webkit-text-fill-color: #64748B !important;
    }

    [data-testid="stTextArea"] label,
    [data-testid="stTextInput"] label {
        color: #EAF2FF !important;
        font-weight: 700 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.write(
        "Register executives and document leadership "
        "experience, technical expertise, business impact "
        "and research confidence."
    )

    with st.form("executive_discovery_form"):

        st.markdown("### 1. Executive Information")

        name = st.text_input("Full Name")
        current_title = st.text_input("Current Title")
        organization = st.text_input("Organization")

        industry = st.selectbox(
            "Industry",
            [
                "EdTech",
                "K-12 Education",
                "Higher Education",
                "Technology",
                "Consulting",
                "Other",
            ],
        )

        col1, col2 = st.columns(2)

        with col1:
            years_experience = st.number_input(
                "Years of Experience",
                min_value=0,
                max_value=70,
                value=10,
                step=1,
            )

        with col2:
            team_size = st.number_input(
                "Team Size",
                min_value=0,
                max_value=100000,
                value=50,
                step=1,
            )

        st.markdown("### 2. Executive Intelligence")

        achievements = st.text_area(
            "Key Achievements",
            placeholder="Describe accomplishments and measurable results...",
            height=150,
        )

        technical_expertise = st.text_area(
            "Technical Expertise",
            placeholder="Describe expertise in AI, technology and analytics...",
            height=150,
        )

        business_impact = st.text_area(
            "Business Impact",
            placeholder="Describe organizational improvements and measurable impact...",
            height=150,
        )

        st.markdown("### 3. Research Tracking")

        research_status = st.selectbox(
            "Research Status",
            database.RESEARCH_STATUSES,
            index=0,
        )

        confidence_level = st.selectbox(
            "Confidence Level",
            database.CONFIDENCE_LEVELS,
            index=1,
        )

        submitted = st.form_submit_button(
            "SAVE EXECUTIVE PROFILE",
            use_container_width=True,
        )

    if submitted:

        if (
            not name.strip()
            or not current_title.strip()
            or not organization.strip()
        ):
            st.error(
                "Name, current title and organization are required."
            )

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
                "research_status": research_status,
                "confidence_level": confidence_level,
            }

            try:

                executive_id = database.add_executive(
                    executive_data
                )

                st.success(
                    f"Executive profile saved successfully: "
                    f"{name.strip()}"
                )

                st.markdown("### 4. Saved Executive Intelligence")

                st.write(f"**Executive ID:** {executive_id}")
                st.write(f"**Name:** {name.strip()}")
                st.write(f"**Position:** {current_title.strip()}")
                st.write(f"**Organization:** {organization.strip()}")

                st.markdown("#### Research Tracking")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Research Status",
                        research_status
                    )

                with col2:
                    st.metric(
                        "Confidence Level",
                        confidence_level
                    )

                st.markdown("#### Key Achievements")
                st.write(achievements.strip() or "Not provided")

                st.markdown("#### Technical Expertise")
                st.write(
                    technical_expertise.strip() or "Not provided"
                )

                st.markdown("#### Business Impact")
                st.write(
                    business_impact.strip() or "Not provided"
                )

                st.info(
                    "The executive profile and research tracking "
                    "information have been saved to SQLite."
                )

            except Exception as error:

                st.error(
                    "The executive profile could not be saved."
                )

                st.exception(error)
