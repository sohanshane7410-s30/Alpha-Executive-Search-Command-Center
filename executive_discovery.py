
import streamlit as st
import database


def executive_discovery_page():
    st.title("🔎 Executive Discovery")
    st.write("Discover, register, and manage executive profiles.")

    st.divider()

    tab1, tab2 = st.tabs(["➕ Register Executive", "✏️ Edit Executive Profile"])

    # REGISTER NEW EXECUTIVE
    with tab1:
        st.subheader("Register New Executive")

        with st.form("register_executive_form"):
            name = st.text_input("Full Name")
            current_title = st.text_input("Current Title")
            organization = st.text_input("Organization")
            industry = st.text_input("Industry")

            years_experience = st.number_input(
                "Years of Experience", min_value=0, max_value=60, value=0
            )
            team_size = st.number_input(
                "Team Size", min_value=0, value=0
            )

            achievements = st.text_area("Key Achievements")
            technical_expertise = st.text_area("Technical Expertise")
            business_impact = st.text_area("Business Impact")

            research_status = st.selectbox(
                "Research Status", database.RESEARCH_STATUSES
            )
            confidence_level = st.selectbox(
                "Confidence Level", database.CONFIDENCE_LEVELS
            )

            submitted = st.form_submit_button("Save Executive")

        if submitted:
            if not name.strip() or not current_title.strip() or not organization.strip():
                st.error("Please enter the name, title, and organization.")
            else:
                executive_data = {
                    "name": name.strip(),
                    "current_title": current_title.strip(),
                    "organization": organization.strip(),
                    "industry": industry.strip(),
                    "years_experience": int(years_experience),
                    "team_size": int(team_size),
                    "achievements": achievements.strip(),
                    "technical_expertise": technical_expertise.strip(),
                    "business_impact": business_impact.strip(),
                    "research_status": research_status,
                    "confidence_level": confidence_level,
                }

                try:
                    executive_id = database.add_executive(executive_data)
                    st.success(f"Executive saved successfully. ID: {executive_id}")
                except ValueError as error:
                    st.error(str(error))
                except Exception as error:
                    st.error(f"Could not save executive: {error}")

    # EDIT EXISTING EXECUTIVE
    with tab2:
        st.subheader("Edit Existing Executive")

        executives = database.get_executives()

        if not executives:
            st.info("No executive profiles found. Register an executive first.")
        else:
            executive_options = {}

            for executive in executives:
                executive_id = executive["id"]
                label = (
                    f'{executive["name"]} — '
                    f'{executive["organization"]} (ID: {executive_id})'
                )
                executive_options[label] = executive_id

            selected_label = st.selectbox(
                "Select an executive",
                list(executive_options.keys())
            )

            selected_id = executive_options[selected_label]
            profile = database.get_executive_by_id(selected_id)

            if profile:
                with st.form("edit_executive_form"):
                    edit_name = st.text_input(
                        "Full Name", value=profile["name"] or ""
                    )
                    edit_title = st.text_input(
                        "Current Title", value=profile["current_title"] or ""
                    )
                    edit_organization = st.text_input(
                        "Organization", value=profile["organization"] or ""
                    )
                    edit_industry = st.text_input(
                        "Industry", value=profile["industry"] or ""
                    )

                    edit_experience = st.number_input(
                        "Years of Experience",
                        min_value=0,
                        max_value=60,
                        value=int(profile["years_experience"] or 0)
                    )
                    edit_team_size = st.number_input(
                        "Team Size",
                        min_value=0,
                        value=int(profile["team_size"] or 0)
                    )

                    edit_achievements = st.text_area(
                        "Key Achievements",
                        value=profile["achievements"] or ""
                    )
                    edit_expertise = st.text_area(
                        "Technical Expertise",
                        value=profile["technical_expertise"] or ""
                    )
                    edit_impact = st.text_area(
                        "Business Impact",
                        value=profile["business_impact"] or ""
                    )

                    edit_status = st.selectbox(
                        "Research Status",
                        database.RESEARCH_STATUSES,
                        index=(
                            database.RESEARCH_STATUSES.index(
                                profile["research_status"]
                            )
                            if profile["research_status"] in database.RESEARCH_STATUSES
                            else 0
                        )
                    )

                    edit_confidence = st.selectbox(
                        "Confidence Level",
                        database.CONFIDENCE_LEVELS,
                        index=(
                            database.CONFIDENCE_LEVELS.index(
                                profile["confidence_level"]
                            )
                            if profile["confidence_level"] in database.CONFIDENCE_LEVELS
                            else 0
                        )
                    )

                    update_submitted = st.form_submit_button(
                        "Update Executive Profile"
                    )

                if update_submitted:
                    if not edit_name.strip() or not edit_title.strip() or not edit_organization.strip():
                        st.error("Name, title, and organization are required.")
                    else:
                        updated_data = {
                            "name": edit_name.strip(),
                            "current_title": edit_title.strip(),
                            "organization": edit_organization.strip(),
                            "industry": edit_industry.strip(),
                            "years_experience": int(edit_experience),
                            "team_size": int(edit_team_size),
                            "achievements": edit_achievements.strip(),
                            "technical_expertise": edit_expertise.strip(),
                            "business_impact": edit_impact.strip(),
                            "research_status": edit_status,
                            "confidence_level": edit_confidence,
                        }

                        try:
                            database.update_executive(selected_id, updated_data)
                            database.update_executive_research_details(
                                selected_id, edit_status, edit_confidence
                            )
                            st.success("Executive profile updated successfully.")
                            st.rerun()
                        except Exception as error:
                            st.error(f"Could not update profile: {error}")
