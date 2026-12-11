
import streamlit as st
import pandas as pd

from database import initialize_database, get_executives
from executive_discovery import executive_discovery_page

st.set_page_config(
    page_title="Alpha Executive Search Command Center",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()

# -----------------------------------
# GLOBAL DESIGN SYSTEM
# -----------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: linear-gradient(135deg, #080d1c, #101a32);
    color: #ffffff;
}

/* Main content */
[data-testid="stMain"] {
    color: #ffffff;
}

/* All headings */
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

/* Main title */
.stApp h1 {
    font-size: 36px !important;
}

/* Subheadings */
.stApp h2 {
    font-size: 27px !important;
}

.stApp h3 {
    font-size: 21px !important;
}

/* Paragraphs and normal text */
.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp [data-testid="stMarkdownContainer"] {
    color: #e5edf9;
}

/* Captions */
.stApp .stCaption,
.stApp [data-testid="stCaptionContainer"] {
    color: #a9bfd8 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0b1224;
    border-right: 1px solid #245078;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #65d5ff !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #17243d;
    padding: 20px;
    border: 1px solid #245078;
    border-radius: 14px;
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
    color: #ffffff !important;
    background: #17243d !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    color: #ffffff !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #0878c9, #13b9e9);
    color: #ffffff !important;
    border: none;
    border-radius: 9px;
    font-weight: bold;
    padding: 10px 20px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    box-shadow: 0 0 18px #13b9e9;
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #245078;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #245078 !important;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# NAVIGATION
# -----------------------------------

st.sidebar.title("🎯 ALPHA")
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
st.sidebar.caption("VERSION 1.0")

# -----------------------------------
# DATA
# -----------------------------------

executives = get_executives()

# -----------------------------------
# DASHBOARD
# -----------------------------------

if page == "Command Dashboard":

    st.title("ALPHA EXECUTIVE SEARCH")
    st.header("COMMAND CENTER")

    st.markdown(
        "Strategic Leadership Discovery & Intelligence Platform"
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("EXECUTIVES DISCOVERED", len(executives))

    with col2:
        st.metric("DATABASE STATUS", "CONNECTED")

    with col3:
        st.metric("PLATFORM STATUS", "OPERATIONAL")

    st.divider()

    st.header("Executive Intelligence Overview")

    if executives:

        df = pd.DataFrame(
            executives,
            columns=[
                "ID", "Name", "Current Title", "Organization",
                "Industry", "Experience", "Team Size",
                "Achievements", "Technical Expertise",
                "Business Impact", "Research Status"
            ]
        )

        st.dataframe(
            df[
                [
                    "Name", "Current Title", "Organization",
                    "Industry", "Experience", "Research Status"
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

    st.header("Platform Modules")

    col1, col2 = st.columns(2)

    with col1:
        st.info("Executive Discovery — Available")

    with col2:
        st.info("Executive Intelligence — Under Development")

    col3, col4 = st.columns(2)

    with col3:
        st.info("Strategic Talent Mapping — Under Development")

    with col4:
        st.info("Evidence Verification — Under Development")

# -----------------------------------
# EXECUTIVE DISCOVERY
# -----------------------------------

elif page == "Executive Discovery":

    executive_discovery_page()

# -----------------------------------
# ABOUT PROJECT
# -----------------------------------

elif page == "About Project":

    st.title("ABOUT ALPHA EXECUTIVE SEARCH")
    st.header("Executive Intelligence Platform")

    st.write("""
    Discover exceptional leaders, investigate achievements,
    map strategic talent markets, verify evidence and build
    meaningful executive relationships.
    """)

    st.header("Technology Stack")

    st.markdown("""
    - Python
    - Streamlit
    - SQLite
    - Pandas
    - Plotly
    """)

    st.success("Platform development is in progress.")

