
import streamlit as st
import pandas as pd

from database import initialize_database, get_executives
from executive_discovery import executive_discovery_page
from achievement_verification import achievement_verification_page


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
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* GLOBAL BACKGROUND */
.stApp {
    background: linear-gradient(
        135deg,
        #080d1c,
        #111b32,
        #101827
    );
    color: #F1F5F9 !important;
}

/* MAIN HEADINGS */
.stApp h1 {
    color: #00E5FF !important;
    font-size: 38px !important;
    font-weight: 900 !important;
    visibility: visible !important;
    opacity: 1 !important;
}

/* SECTION HEADINGS */
.stApp h2 {
    color: #FFD700 !important;
    font-size: 30px !important;
    font-weight: 800 !important;
    visibility: visible !important;
    opacity: 1 !important;
}

/* SUBHEADINGS */
.stApp h3 {
    color: #FF8C42 !important;
    font-size: 24px !important;
    font-weight: 800 !important;
    visibility: visible !important;
    opacity: 1 !important;
}

/* SMALL HEADINGS */
.stApp h4,
.stApp h5,
.stApp h6 {
    color: #FFFFFF !important;
    font-weight: 700 !important;
    visibility: visible !important;
    opacity: 1 !important;
}

/* GENERAL TEXT */
.stApp p,
.stApp li,
.stApp label,
.stApp [data-testid="stMarkdownContainer"] {
    color: #F1F5F9 !important;
}

/* INPUT FIELDS */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stDateInput input,
.stTimeInput input {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    background-color: #FFFFFF !important;
    caret-color: #000000 !important;
}

/* PLACEHOLDER */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
}

/* SELECT BOX */
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #000000 !important;
}

/* MULTISELECT */
.stMultiSelect div[data-baseweb="select"] * {
    color: #000000 !important;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #101a30,
        #080d1c
    );
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #00E5FF !important;
    font-weight: 800 !important;
}

/* BUTTONS */
.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(
        90deg,
        #0066FF,
        #00C6FF
    ) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    transition: 0.3s ease !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 18px #00C6FF;
}

/* METRICS */
[data-testid="stMetric"] {
    background: #17243B !important;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #00BCD4;
}

[data-testid="stMetricLabel"] {
    color: #FFFFFF !important;
}

[data-testid="stMetricValue"] {
    color: #00E5FF !important;
}

/* DATAFRAME */
.stDataFrame {
    border: 1px solid #00BCD4;
    border-radius: 10px;
}

/* DIVIDERS */
hr {
    border-color: #00BCD4 !important;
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
        "Achievement Verification",
        "About Project"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "Alpha Executive Intelligence Platform"
)

st.sidebar.caption(
    "Strategic Talent Research"
)


# ==========================================
# COMMAND DASHBOARD
# ==========================================

if page == "Command Dashboard":

    st.title(
        "🎯 Alpha Executive Search Command Center"
    )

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
            "Platform Status",
            "ACTIVE"
        )

    with col3:
        st.metric(
            "Research Modules",
            "IN PROGRESS"
        )

    st.markdown("---")

    st.header("Executive Intelligence Overview")

    if total_executives > 0:

        st.success(
            f"{total_executives} executive record(s) found."
        )

        try:

            records = [
                dict(record)
                if not isinstance(record, dict)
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

    st.header("Platform Capabilities")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🔎 Executive Discovery")

        st.write(
            "Identify and document exceptional executives."
        )

        st.subheader("🏆 Achievement Verification")

        st.write(
            "Document executive achievements and evaluate "
            "supporting evidence."
        )

    with col2:

        st.subheader("📊 Strategic Talent Intelligence")

        st.write(
            "Analyze leadership experience and achievements."
        )

        st.subheader("🤝 Relationship Intelligence")

        st.write(
            "Build and manage executive relationships."
        )


# ==========================================
# EXECUTIVE DISCOVERY
# ==========================================

elif page == "Executive Discovery":

    executive_discovery_page()


# ==========================================
# ACHIEVEMENT VERIFICATION
# ==========================================

elif page == "Achievement Verification":

    achievement_verification_page()


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.title("About Alpha Executive Search")

    st.header(
        "Executive Intelligence Research Platform"
    )

    st.write("""
    This platform supports strategic executive research
    and talent intelligence.
    """)

    st.subheader("Core Objectives")

    st.markdown("""
    - Discover exceptional executives.
    - Research professional achievements.
    - Evaluate leadership experience.
    - Analyze technical expertise.
    - Document business impact.
    - Verify achievement evidence.
    - Build executive relationships.
    - Generate structured intelligence reports.
    """)

    st.subheader("Technology Stack")

    st.markdown("""
    - Python
    - Streamlit
    - SQLite
    - Pandas
    """)

    st.markdown("---")

    st.success(
        "Alpha Executive Search Command Center"
    )
