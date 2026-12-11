
import streamlit as st
import database


def executive_discovery_page():

    st.title("Executive Discovery")
    st.subheader("Executive Intelligence Registration")

    st.markdown("""
    <style>
    .stTextArea label,
    .stTextInput label,
    .stSelectbox label,
    .stNumberInput label {
        color: #EAF2FF !important;
        font-weight: 700 !important;
    }

    .stTextArea textarea,
    .stTextInput input {
        color: #FFFFFF !important;
        background-color: #111827 !important;
        caret-color: #00F5FF !important;
    }

    .stTextArea textarea::placeholder,
    .stTextInput input::placeholder {
        color: #A8B5CC !important;
        opacity: 1 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.write(
        "Register an executive and document their leadership "
        "experience, technical expertise, and business impact."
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
            )

        with col2:
            team_size = st.number_input(
                "Team Size",
                min_value=0,
                max_value=100000,
                value=50,
            )

        st.markdown("### 2. Executive Intelligence")

        achievements = st.text_area(
            "Key Achievements",
            placeholder=(
                "Describe important accomplishments, "
                "transformations, and measurable results..."
            ),
            height=140,
        )

        technical_expertise = st.text_area(
            "Technical Expertise",
            placeholder=(
                "Describe expertise in AI, technology, "
                "education systems, analytics, or other fields..."
            ),
            height=140,
        )

        business_impact = st.text_area(
            "Business Impact",
            placeholder=(
                "Describe measurable organizational results, "
                "growth, efficiency improvements, or strategic impact..."
            ),
            height=140,
        )

        submitted = st.form_submit_button(
            "SAVE EXECUTIVE PROFILE",
            use_container_width=True,
        )

    if submitted:

        if not name.strip() or not current_title.strip() or not organization.strip():
            st.error(
                "Please provide the executive's name, "
                "current title, and organization."
            )
            return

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
        }

        try:
            database.add_executive(executive_data)

            st.success(
                f"Executive profile saved successfully: {name.strip()}"
            )

            st.markdown("### 3. Saved Information")

            st.markdown("**Key Achievements**")
            st.text(achievements.strip() or "Not provided")

            st.markdown("**Technical Expertise**")
            st.text(technical_expertise.strip() or "Not provided")

            st.markdown("**Business Impact**")
            st.text(business_impact.strip() or "Not provided")

            st.info(
                "Open Executive Directory to view the registered profile."
            )

        except Exception as error:
            st.error("The executive profile could not be saved.")
            st.code(str(error))
