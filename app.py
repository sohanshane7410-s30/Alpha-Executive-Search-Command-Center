
import streamlit as st
import pandas as pd
import importlib

from database import initialize_database, get_executives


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
}

.stButton > button:hover {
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
# MODULE LOADER
# --------------------------------------------------

def load_page(module_name, function_name):

    try:
        module = importlib.import_module(module_name)
        page_function = getattr(module, function_name)
        page_function()

    except ModuleNotFoundError as error:

        st.error("A required Python module could not be found.")

        st.code(str(error))

        st.warning(
            f"Check that {module_name}.py exists in the main "
            "GitHub repository folder and that its imports are installed."
        )

    except AttributeError as error:

        st.error("The expected page function was not found.")
        st.code(str(error))

        st.info(
            f"Check that {module_name}.py contains "
            f"def {function_name}():"
        )

    except Exception as error:

        st.error("This page encountered an unexpected error.")
        st.code(str(error))


# --------------------------------------------------
# SIDEBAR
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
# COMMAND DASHBOARD
# --------------------------------------------------

if page == "Command Dashboard":

    st.title("ALPHA EXECUTIVE SEARCH COMMAND CENTER")

    st.caption(
        "A structured intelligence platform for executive discovery, "
        "research, and talent assessment."
    )

    st.markdown("---")

    executives = get_executives()

    total_executives = len(executives)

    status_counts = {}

    for executive in executives:
        status = executive[10] or "New"
        status_counts[status] = status_counts.get(status, 0) + 1

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Executives Discovered", total_executives)
    col2.metric("Researching", status_counts.get("Researching", 0))
    col3.metric("Verified", status_counts.get("Verified", 0))
    col4.metric("Shortlisted", status_counts.get("Shortlisted", 0))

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
            "Start with Executive Discovery."
        )

    st.markdown("---")

    st.subheader("Intelligence Modules")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 01 — Executive Discovery")
        st.write("Register leadership candidates.")

        st.markdown("### 02 — Executive Directory")
        st.write("Search and examine executive profiles.")

        st.markdown("### 03 — Research Tracker")
        st.write("Monitor research progress.")

    with col2:
        st.markdown("### 04 — Intelligence Research")
        st.write("Record findings and supporting sources.")

        st.markdown("### 05 — Research Quality Audit")
        st.write("Review documentation gaps and verification.")

        st.markdown("### 06 — Future Modules")
        st.write("Talent mapping and opportunity matching.")


# --------------------------------------------------
# EXECUTIVE DISCOVERY
# --------------------------------------------------

elif page == "Executive Discovery":

    load_page(
        "executive_discovery",
        "executive_discovery_page"
    )


# --------------------------------------------------
# EXECUTIVE DIRECTORY
# --------------------------------------------------

elif page == "Executive Directory":

    load_page(
        "executive_directory",
        "executive_directory_page"
    )


# --------------------------------------------------
# RESEARCH TRACKER
# --------------------------------------------------

elif page == "Research Tracker":

    load_page(
        "research_tracker",
        "research_tracker_page"
    )


# --------------------------------------------------
# INTELLIGENCE RESEARCH
# --------------------------------------------------

elif page == "Intelligence Research":

    load_page(
        "intelligence_research",
        "intelligence_research_page"
    )


# --------------------------------------------------
# RESEARCH QUALITY AUDIT
# --------------------------------------------------

elif page == "Research Quality Audit":

    load_page(
        "research_quality",
        "research_quality_page"
    )


# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

elif page == "About Project":

    st.title("ABOUT THE COMMAND CENTER")

    st.write(
        "The Alpha Executive Search Command Center is a portfolio "
        "demonstration project for executive discovery, research, "
        "and talent intelligence."
    )

    st.subheader("Current Capabilities")

    st.markdown("""
    - Executive discovery and profile registration
    - Executive directory and search
    - Research pipeline tracking
    - Structured intelligence research
    - Source recording
    - Confidence assessment
    - Verification tracking
    - Research documentation audits
    - CSV audit exports
    """)

    st.warning(
        "The platform organizes research records. It does not "
        "independently verify claims or source reliability."
    )

    st.caption("Alpha Executive Search Command Center")


st.sidebar.markdown("---")
st.sidebar.caption("SYSTEM VERSION 2.0")
