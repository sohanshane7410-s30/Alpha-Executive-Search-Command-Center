
import streamlit as st
import pandas as pd

from database import initialize_database, get_executives

from executive_discovery import executive_discovery_page
from executive_directory import executive_directory_page
from research_tracker import research_tracker_page
from intelligence_research import intelligence_research_page
from research_quality import research_quality_page


st.set_page_config(
    page_title="Alpha Executive Search Command Center",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()


# --------------------------------------------------
# DESIGN SYSTEM
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at top right, #142b46 0%, transparent 35%),
        linear-gradient(135deg, #07111f, #0b1628 55%, #101d33);
    color: #f0f6ff;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #081321, #101f35);
    border-right: 1px solid #1d4963;
}

h1, h2, h3 {
    color: #55d9ff !important;
    font-weight: 800 !important;
}

p, label, span {
    color: #dce9f7;
}

.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #087eae, #12b8d4);
    color: white;
    border: 1px solid #42d9ff;
    border-radius: 9px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(90deg, #12b8d4, #087eae);
    border: 1px solid white;
    transform: translateY(-2px);
}

[data-testid="stMetric"] {
    background: rgba(17, 43, 68, 0.8);
    border: 1px solid #245575;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #245575;
    border-radius: 10px;
}

hr {
    border-color: #245575;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.markdown("# ALPHA")
st.sidebar.markdown("### EXECUTIVE INTELLIGENCE")
st.sidebar.caption("Research and Talent Discovery Platform")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "COMMAND NAVIGATION",
    [
        "Command Dashboard",
        "Executive Discovery",
        "Executive Directory",
        "Research Tracker",
        "Intelligence Research",
        "Research Quality Audit",
        "About Project"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("ALPHA EXECUTIVE SEARCH COMMAND CENTER")
st.sidebar.caption("Portfolio Demonstration Platform")


# --------------------------------------------------
# DATA
# --------------------------------------------------

executives = get_executives()

total_executives = len(executives)

status_counts = {}

for executive in executives:
    status = executive[10] or "New"
    status_counts[status] = status_counts.get(status, 0) + 1


# --------------------------------------------------
# COMMAND DASHBOARD
# --------------------------------------------------

if page == "Command Dashboard":

    st.title("ALPHA EXECUTIVE SEARCH COMMAND CENTER")

    st.caption(
        "A structured intelligence platform for executive discovery, "
        "research, and talent assessment."
    )

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Executives Discovered", total_executives)

    col2.metric(
        "Researching",
        status_counts.get("Researching", 0)
    )

    col3.metric(
        "Verified",
        status_counts.get("Verified", 0)
    )

    col4.metric(
        "Shortlisted",
        status_counts.get("Shortlisted", 0)
    )

    st.markdown("---")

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
            "No executives have been added yet. "
            "Start by opening Executive Discovery."
        )

    st.markdown("---")

    st.subheader("Intelligence Modules")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 01 — Executive Discovery")
        st.write("Build a structured directory of leadership candidates.")

        st.markdown("### 02 — Executive Directory")
        st.write("Search and examine executive profiles.")

        st.markdown("### 03 — Research Tracker")
        st.write("Monitor the progress of executive research.")

    with col2:

        st.markdown("### 04 — Intelligence Research")
        st.write("Record findings, sources, confidence, and verification.")

        st.markdown("### 05 — Research Quality Audit")
        st.write("Review documentation gaps and evidence records.")

        st.markdown("### 06 — Future Intelligence Modules")
        st.write("Talent mapping, evidence analysis, and opportunity matching.")


# --------------------------------------------------
# EXECUTIVE DISCOVERY
# --------------------------------------------------

elif page == "Executive Discovery":

    executive_discovery_page()


# --------------------------------------------------
# EXECUTIVE DIRECTORY
# --------------------------------------------------

elif page == "Executive Directory":

    executive_directory_page()


# --------------------------------------------------
# RESEARCH TRACKER
# --------------------------------------------------

elif page == "Research Tracker":

    research_tracker_page()


# --------------------------------------------------
# INTELLIGENCE RESEARCH
# --------------------------------------------------

elif page == "Intelligence Research":

    intelligence_research_page()


# --------------------------------------------------
# RESEARCH QUALITY AUDIT
# --------------------------------------------------

elif page == "Research Quality Audit":

    research_quality_page()


# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

elif page == "About Project":

    st.title("ABOUT THE COMMAND CENTER")

    st.write(
        "The Alpha Executive Search Command Center is a portfolio "
        "demonstration project designed to organize executive discovery, "
        "research, and talent intelligence workflows."
    )

    st.subheader("Current Capabilities")

    st.markdown("""
    - Executive discovery and profile creation
    - Executive directory and search
    - Research pipeline tracking
    - Structured intelligence research
    - Source URL recording
    - Research confidence assessment
    - Verification status tracking
    - Research documentation quality audits
    - CSV audit exports
    """)

    st.warning(
        "This platform organizes research records. It does not independently "
        "verify claims or establish that a source is reliable."
    )

    st.caption("Built as an executive research portfolio project.")
