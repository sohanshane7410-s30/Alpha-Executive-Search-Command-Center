
import streamlit as st
import database


def executive_discovery_page():

    st.title("Executive Discovery")
    st.subheader("Executive Intelligence Registration")

    # Ensure entered text is clearly visible on white input fields.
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
        opacity: 1 !important;
    }

    [data-testid="stTextArea"] label,
    [data-testid="stTextInput"] label {
        color: #EAF2FF !important;
        font-weight: 700 !important;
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
            placeholder="Describe important accomplishments and measurable results...",
            height=150,
        )

        technical_expertise = st.text_area(
            "Technical Expertise",
            placeholder="Describe expertise in AI, technology, analytics, and other fields...",
            height=150,
        )

        business_impact = st.text_area(
            "Business Impact",
            placeholder="Describe organizational improvements, growth, and measurable impact...",
            height=150,
        )

        submitted = st.form_submit_button(
            "SAVE EXECUTIVE PROFILE",
            use_container_width=True,
        )

    if submitted:

        if not name.strip() or not current_title.strip() or not organization.strip():
            st.error("Name, current title, and organization are required.")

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
            }

            try:
                database.add_executive(executive_data)

                st.success(
                    f"Executive profile saved successfully: {name.strip()}"
                )

                st.markdown("### 3. Saved Executive Intelligence")

                st.markdown("**Key Achievements**")
                st.write(achievements.strip() or "Not provided")

                st.markdown("**Technical Expertise**")
                st.write(technical_expertise.strip() or "Not provided")

                st.markdown("**Business Impact**")
                st.write(business_impact.strip() or "Not provided")

                st.info(
                    "Check Executive Directory to confirm the saved profile."
                )

            except Exception as error:
                st.error("The executive profile could not be saved.")
                st.code(str(error))
