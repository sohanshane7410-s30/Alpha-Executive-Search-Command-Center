
import streamlit as st
import database


def executive_discovery_page():
    st.title("Executive Discovery")
    st.subheader("Register and organize executive profiles")

    st.write(
        "Add an executive to the command center. "
        "Use fictional information for this application test."
    )

    with st.form("executive_discovery_form"):
        st.markdown("### Executive Profile")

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

        achievements = st.text_area(
            "Key Achievements",
            placeholder="Describe measurable achievements...",
        )

        technical_expertise = st.text_area(
            "Technical Expertise",
            placeholder="List relevant areas of expertise...",
        )

        business_impact = st.text_area(
            "Business Impact",
            placeholder="Describe the executive's organizational impact...",
        )

        submitted = st.form_submit_button(
            "SAVE EXECUTIVE PROFILE",
            use_container_width=True,
        )

    if submitted:
        if not name.strip() or not current_title.strip() or not organization.strip():
            st.error(
                "Please enter the executive's name, current title, "
                "and organization."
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
            st.success(f"Executive profile saved successfully: {name.strip()}")
            st.info(
                "Next, open Executive Directory to confirm that "
                "the profile appears."
            )
        except Exception as error:
            st.error("The executive profile could not be saved.")
            st.code(str(error))
