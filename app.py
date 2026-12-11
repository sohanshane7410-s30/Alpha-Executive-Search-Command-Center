
import streamlit as st
import pandas as pd

from database import initialize_database, get_executives
from executive_discovery import executive_discovery_page
from executive_directory import executive_directory_page

st.set_page_config(
    page_title="Alpha Executive Search Command Center",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080d1c, #101a32);
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background: #0b1224;
    border-right: 1px solid #245078;
}

.stApp h1, .stApp h2, .stApp h3,
.stApp h4, .stApp h5 {
    color: #65d5ff !important;
    font-weight: 800 !important;
}

.stApp p, .stApp label,
.stApp span, .stApp li {
    color: #e5edf9;
}

[data-testid="stMetric"] {
    background: #17243d;
    padding: 20px;
    border: 1px solid #245078;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #0878c9, #13b9e9);
    color: white !important;
    border: none;
    border-radius: 9px;
    font-weight: bold;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    box-shadow: 0 0 18px #13b9e9;
}

hr {
    border-color: #245078 !important;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🎯 ALPHA")
st.sidebar.caption("EXECUTIVE SEARCH INTELLIGENCE")
st.sidebar.divider()

page = st.sidebar.radio(
    "COMMAND NAVIGATION",
    [
        "Command Dashboard",
        "Executive Discovery",
        "Executive Directory",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.caption("ALPHA EXECUTIVE SEARCH")
st.sidebar.caption("VERSION 1.0")

executives = get_executives()

if page == "Command Dashboard":

    st.title("ALPHA EXECUTIVE SEARCH")
    st.header("COMMAND CENTER")

    st.write("Strategic Leadership Discovery & Intelligence Platform")

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("EXECUTIVES DISCOVERED", len(executives))

    with col2:
        st.metric("DATABASE STATUS", "CONNECTED")

    with col3:
        st.metric("PLATFORM STATUS", "OPERATIONAL")

    st.divider()

    st.header("EXECUTIVE INTELLIGENCE OVERVIEW")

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
                    "Name",
                    "Current Title",
                    "Organization",
                    "Industry",
                    "Research Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No executives registered yet.")

    st.divider()

    st.header("PLATFORM MODULES")

    col1, col2 = st.columns(2)

    with col1:
        st.success("Executive Discovery — Available")

    with col2:
        st.success("Executive Directory — Available")

    col3, col4 = st.columns(2)

    with col3:
        st.info("Executive Intelligence — Under Development")

    with col4:
        st.info("Evidence Verification — Under Development")

elif page == "Executive Discovery":

    executive_discovery_page()

elif page == "Executive Directory":

    executive_directory_page()

elif page == "About Project":

    st.title("ABOUT ALPHA EXECUTIVE SEARCH")
    st.header("Executive Intelligence Platform")

    st.write("""
    A platform for discovering exceptional leaders,
    investigating achievements, mapping talent markets,
    verifying evidence and building executive relationships.
    """)

    st.header("TECHNOLOGY STACK")

    st.markdown("""
    - Python
    - Streamlit
    - SQLite
    - Pandas
    - Plotly
    """)

    st.success("Platform development is in progress.")
