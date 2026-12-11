
import streamlit as st
import pandas as pd

from database import initialize_database, get_executives
from executive_discovery import executive_discovery_page

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Alpha Executive Search Command Center",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# DATABASE INITIALIZATION
# ----------------------------------

initialize_database()

# ----------------------------------
# CUSTOM DESIGN
# ----------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080d1c, #101a32);
    color: white;
}

[data-testid="stSidebar"] {
    background: #0b1224;
    border-right: 1px solid #1d3557;
}

h1, h2, h3 {
    color: #65d5ff !important;
}

.stMetric {
    background: #17243d;
    padding: 20px;
    border: 1px solid #245078;
    border-radius: 14px;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #0878c9, #13b9e9);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #13b9e9;
    box-shadow: 0 0 15px #13b9e9;
    color: white;
}

hr {
    border-color: #245078;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.markdown("# 🎯 ALPHA")
st.sidebar.caption("EXECUTIVE SEARCH INTELLIGENCE")
st.sidebar.divider()

page = st.sidebar.radio(
    "COMMAND NAVIGATION",
    [
        "Command Dashboard",
        "Executive Discovery",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.caption("ALPHA EXECUTIVE SEARCH")
st.sidebar.caption("Version 1.0")

# ----------------------------------
# LOAD EXECUTIVE DATA
# ----------------------------------

executives = get_executives()

# ----------------------------------
# COMMAND DASHBOARD
# ----------------------------------

if page == "Command Dashboard":

    st.title("ALPHA EXECUTIVE SEARCH")
    st.markdown("### COMMAND CENTER")

    st.caption(
        "Strategic Leadership Discovery & Intelligence Platform"
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "EXECUTIVES DISCOVERED",
            len(executives)
        )

    with col2:
        st.metric(
            "DATABASE STATUS",
            "CONNECTED"
        )

    with col3:
        st.metric(
            "PLATFORM STATUS",
            "OPERATIONAL"
        )

    st.divider()

    st.subheader("Executive Intelligence Overview")

    if executives:

        df = pd.DataFrame(
            executives,
            columns=[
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
        )

        st.dataframe(
            df[
                [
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

    else:

        st.info(
            "No executives registered yet. "
            "Open Executive Discovery to add your first executive."
        )

    st.divider()

    st.subheader("Platform Modules")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🔎 Executive Discovery — Available")

    with col2:
        st.info("🧠 Executive Intelligence — Under Development")

    col3, col4 = st.columns(2)

    with col3:
        st.info("🌐 Strategic Talent Mapping — Under Development")

    with col4:
        st.info("📊 Evidence Verification — Under Development")


# ----------------------------------
# EXECUTIVE DISCOVERY
# ----------------------------------

elif page == "Executive Discovery":

    executive_discovery_page()


# ----------------------------------
# ABOUT PROJECT
# ----------------------------------

elif page == "About Project":

    st.title("ABOUT ALPHA EXECUTIVE SEARCH")

    st.markdown("""
    ### Executive Intelligence Platform

    Alpha Executive Search Command Center is designed
    to support advanced executive research and talent discovery.

    **Core capabilities:**

    - Discover exceptional leaders.
    - Investigate executive backgrounds.
    - Evaluate leadership achievements.
    - Map strategic talent markets.
    - Verify evidence and claims.
    - Build executive relationships.
    - Match executives to strategic opportunities.

    ### Technology Stack

    - Python
    - Streamlit
    - SQLite
    - Pandas
    - Plotly

    ### Development Philosophy

    Evidence-based research, structured intelligence,
    transparent scoring and responsible data management.
    """)

    st.success("Alpha Executive Search platform is operational.")
