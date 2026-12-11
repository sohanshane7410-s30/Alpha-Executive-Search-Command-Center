
import streamlit as st
import pandas as pd

from database import initialize_database, get_executives
from executive_discovery import executive_discovery_page
from executive_directory import executive_directory_page
from research_tracker import research_tracker_page


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Alpha Executive Search Command Center",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

initialize_database()


# ==========================================
# FUTURISTIC DESIGN SYSTEM
# ==========================================

st.markdown("""
<style>

/* Main background */

.stApp {
    background:
        radial-gradient(circle at top right, #142c50 0%, transparent 35%),
        linear-gradient(135deg, #070b18, #101a32);
    color: #ffffff;
}

/* Main content */

[data-testid="stMain"] {
    background: transparent;
}

/* Headings */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6 {
    color: #65d5ff !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}

/* Heading sizes */

.stApp h1 {
    font-size: 38px !important;
}

.stApp h2 {
    font-size: 29px !important;
}

.stApp h3 {
    font-size: 22px !important;
}

/* Text visibility */

.stApp p,
.stApp label,
.stApp li,
.stApp [data-testid="stMarkdownContainer"] {
    color: #e5edf9;
}

/* Captions */

[data-testid="stCaptionContainer"] {
    color: #a9bfd8 !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #091326;
    border-right: 1px solid #245078;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #65d5ff !important;
}

/* Metrics */

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #172943, #101c32);
    padding: 22px;
    border: 1px solid #245078;
    border-radius: 14px;
    box-shadow: 0 4px 18px rgba(0, 150, 255, 0.08);
}

[data-testid="stMetricLabel"] {
    color: #b9cce5 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* Input fields */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #17243d !important;
    color: #ffffff !important;
    border: 1px solid #31567d !important;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #0878c9, #13b9e9);
    color: #ffffff !important;
    border: none;
    border-radius: 9px;
    font-weight: bold;
    transition: 0.3s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    box-shadow: 0 0 20px #13b9e9;
    transform: translateY(-2px);
}

/* Dividers */

hr {
    border-color: #245078 !important;
}

/* Dataframes */

[data-testid="stDataFrame"] {
    border: 1px solid #245078;
    border-radius: 10px;
}

/* Success messages */

[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("# 🎯 ALPHA")
st.sidebar.markdown("### EXECUTIVE INTELLIGENCE")
st.sidebar.caption("STRATEGIC TALENT DISCOVERY")

st.sidebar.divider()

page = st.sidebar.radio(
    "COMMAND NAVIGATION",
    [
        "Command Dashboard",
        "Executive Discovery",
        "Executive Directory",
        "Research Tracker",
        "About Project"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("**SYSTEM STATUS**")
st.sidebar.success("Platform Online")

st.sidebar.caption("ALPHA EXECUTIVE SEARCH")
st.sidebar.caption("VERSION 1.0")


# ==========================================
# LOAD EXECUTIVE RECORDS
# ==========================================

executives = get_executives()


# ==========================================
# COMMAND DASHBOARD
# ==========================================

if page == "Command Dashboard":

    st.title("ALPHA EXECUTIVE SEARCH")
    st.header("COMMAND CENTER")

    st.markdown(
        "Strategic Leadership Discovery & Intelligence Platform"
    )

    st.divider()

    # Main metrics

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

    # Executive overview

    st.header("EXECUTIVE INTELLIGENCE OVERVIEW")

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
            "Open Executive Discovery to register your first executive."
        )

    st.divider()

    # Platform modules

    st.header("INTELLIGENCE MODULES")

    col1, col2 = st.columns(2)

    with col1:
        st.success("01 — Executive Discovery")
        st.caption("Register and identify leadership talent.")

    with col2:
        st.success("02 — Executive Directory")
        st.caption("Search and investigate executive profiles.")

    col3, col4 = st.columns(2)

    with col3:
        st.success("03 — Research Tracker")
        st.caption("Monitor investigation progress.")

    with col4:
        st.info("04 — Executive Intelligence")
        st.caption("Advanced research module under development.")

    col5, col6 = st.columns(2)

    with col5:
        st.info("05 — Evidence Verification")
        st.caption("Verify achievements and supporting evidence.")

    with col6:
        st.info("06 — Strategic Talent Mapping")
        st.caption("Map exceptional leaders across organizations.")


# ==========================================
# EXECUTIVE DISCOVERY
# ==========================================

elif page == "Executive Discovery":

    executive_discovery_page()


# ==========================================
# EXECUTIVE DIRECTORY
# ==========================================

elif page == "Executive Directory":

    executive_directory_page()


# ==========================================
# RESEARCH TRACKER
# ==========================================

elif page == "Research Tracker":

    research_tracker_page()


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.title("ABOUT ALPHA EXECUTIVE SEARCH")

    st.header("Executive Intelligence Platform")

    st.markdown("""
    Alpha Executive Search Command Center is an integrated
    executive research and strategic talent discovery platform.

    Its purpose is to help researchers:

    - Discover exceptional leaders.
    - Investigate executive backgrounds.
    - Evaluate leadership achievements.
    - Map strategic talent markets.
    - Verify evidence and claims.
    - Build executive relationships.
    - Match executives to strategic opportunities.
    """)

    st.divider()

    st.header("TECHNOLOGY STACK")

    st.markdown("""
    - Python
    - Streamlit
    - SQLite
    - Pandas
    - Plotly
    """)

    st.divider()

    st.header("DEVELOPMENT PRINCIPLES")

    st.markdown("""
    - Evidence-based research.
    - Transparent evaluation.
    - Structured executive intelligence.
    - Responsible data management.
    - Reliable and maintainable software.
    """)

    st.success("Alpha Executive Search platform is operational.")
