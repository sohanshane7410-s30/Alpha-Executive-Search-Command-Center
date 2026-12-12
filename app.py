
import streamlit as st
import pandas as pd

from database import initialize_database, get_executives
from executive_discovery import executive_discovery_page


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
# CUSTOM DESIGN AND CSS
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #080d1c, #111b32, #101827);
    color: #ffffff;
}

/* Headings */
h1, h2, h3 {
    color: #00e5ff !important;
}

/* General text */
p, label, span {
    color: inherit;
}

/* Text input fields */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stDateInput input,
.stTimeInput input {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    background-color: #ffffff !important;
    caret-color: #000000 !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    background-color: #ffffff !important;
    color: #000000 !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #000000 !important;
}

/* Multiselect */
.stMultiSelect div[data-baseweb="select"] * {
    color: #000000 !important;
}

/* Placeholder */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a30, #080d1c);
}

/* Buttons */
.stButton button {
    background: linear-gradient(90deg, #0066ff, #00c6ff);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 15px #00c6ff;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #17243b;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #00bcd4;
}

/* Dataframes */
.stDataFrame {
    border: 1px solid #00bcd4;
    border-radius: 10px;
}

/* Horizontal separator */
hr {
    border-color: #00bcd4;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

try:
    initialize_database()
except Exception as e:
    st.error("Database initialization failed.")
    st.exception(e)
    st.stop()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("""
# 🎯 ALPHA
## EXECUTIVE SEARCH
### COMMAND CENTER
---
""")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Command Dashboard",
        "Executive Discovery",
        "About Project"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Alpha Executive Intelligence Platform")
st.sidebar.caption("Built for strategic talent research")


# ==========================================
# COMMAND DASHBOARD
# ==========================================

if page == "Command Dashboard":

    st.title("🎯 Alpha Executive Search Command Center")

    st.markdown("""
    ### Strategic Talent Intelligence Platform

    Discover exceptional leaders. Research their achievements.
    Evaluate leadership potential. Build meaningful relationships.
    """)

    st.markdown("---")

    try:
        executives = get_executives()

        if executives is None:
            executives = []

        total_executives = len(executives)

    except Exception as e:
        st.error("Could not retrieve executive records.")
        st.exception(e)
        executives = []
        total_executives = 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Executives Discovered",
            total_executives
        )

    with col2:
        st.metric(
            "Intelligence Platform",
            "ACTIVE"
        )

    with col3:
        st.metric(
            "Research Modules",
            "IN PROGRESS"
        )

    st.markdown("---")

    st.subheader("Executive Intelligence Overview")

    if total_executives > 0:

        st.success(
            f"{total_executives} executive record(s) found."
        )

        try:
            records = [
                dict(record) if not isinstance(record, dict)
                else record
                for record in executives
            ]

            st.dataframe(
                pd.DataFrame(records),
                use_container_width=True,
                hide_index=True
            )

        except Exception:
            st.write(executives)

    else:
        st.info(
            "No executives found. Visit Executive Discovery "
            "to add your first executive."
        )

    st.markdown("---")

    st.subheader("Platform Capabilities")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **🔎 Executive Discovery**

        Identify and document exceptional executives.

        **📊 Strategic Talent Intelligence**

        Analyze leadership experience and achievements.
        """)

    with col2:
        st.markdown("""
        **🧠 Leadership Intelligence**

        Evaluate leadership capabilities and business impact.

        **🤝 Relationship Intelligence**

        Build and manage executive relationships.
        """)


# ==========================================
# EXECUTIVE DISCOVERY
# ==========================================

elif page == "Executive Discovery":

    executive_discovery_page()


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.title("About Alpha Executive Search")

    st.markdown("""
    ### Executive Intelligence Research Platform

    This platform is designed to support strategic executive
    research and talent intelligence.

    **Core objectives:**

    - Discover exceptional executives.
    - Research professional achievements.
    - Evaluate leadership experience.
    - Analyze technical expertise.
    - Document business impact.
    - Build executive relationships.
    - Generate structured intelligence reports.

    ### Technology Stack

    - Python
    - Streamlit
    - SQLite
    - Pandas

    ### Project Philosophy

    Exceptional talent discovery requires more than collecting
    names and job titles. It requires evidence, research,
    judgment, and strategic thinking.
    """)

    st.markdown("---")

    st.info("Alpha Executive Search Command Center")
