
import streamlit as st
import pandas as pd

from database import initialize_database, get_executives

st.set_page_config(
    page_title="Alpha Executive Search Command Center",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
initialize_database()

# Custom styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080d1c, #101a32);
    color: white;
}
[data-testid="stSidebar"] {
    background: #0b1224;
}
h1, h2, h3 {
    color: #65d5ff !important;
}
.metric-card {
    background: #17243d;
    padding: 22px;
    border: 1px solid #245078;
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🎯 ALPHA")
st.sidebar.caption("EXECUTIVE SEARCH INTELLIGENCE")
page = st.sidebar.radio(
    "NAVIGATION",
    ["Command Dashboard", "About Project"]
)

# Load database records
executives = get_executives()

if page == "Command Dashboard":

    st.title("ALPHA EXECUTIVE SEARCH")
    st.markdown("### COMMAND CENTER")
    st.caption("Strategic Leadership Discovery & Intelligence Platform")

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("EXECUTIVES DISCOVERED", len(executives))

    with col2:
        st.metric("RESEARCH STATUS", "Operational")

    with col3:
        st.metric("DATABASE", "Connected")

    st.divider()

    st.subheader("Intelligence Overview")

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
            df[["Name", "Current Title", "Organization",
                "Industry", "Research Status"]],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info(
            "No executive records found. "
            "The Executive Discovery module is ready for development."
        )

    st.success("Executive database successfully connected.")

elif page == "About Project":

    st.title("About Alpha Executive Search")

    st.markdown("""
    The Alpha Executive Search Command Center is an
    executive intelligence platform designed to:

    - Discover exceptional leaders.
    - Investigate leadership achievements.
    - Map strategic talent markets.
    - Verify executive evidence.
    - Build professional relationships.
    - Match executives to strategic opportunities.

    **Technology Stack**

    - Python
    - Streamlit
    - SQLite
    - Pandas
    - Plotly
    """)

    st.info("Platform development is in progress.")
