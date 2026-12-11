
import streamlit as st
import pandas as pd

from database import get_research_notes


def calculate_documentation_score(row):
    """
    Measures documentation completeness.
    This does not measure whether a research claim is true.
    """

    score = 0

    if str(row["Source Name"]).strip():
        score += 15

    if str(row["Source URL"]).strip():
        score += 30

    if row["Verification"] == "Verified":
        score += 35

    if row["Confidence"] == "High":
        score += 20
    elif row["Confidence"] == "Medium":
        score += 10

    return score


def identify_research_issues(row):

    issues = []

    if not str(row["Source Name"]).strip():
        issues.append("Missing source name")

    if not str(row["Source URL"]).strip():
        issues.append("Missing source URL")

    if row["Verification"] != "Verified":
        issues.append("Verification incomplete")

    if row["Confidence"] == "Low":
        issues.append("Low confidence")

    return issues


def research_quality_page():

    st.title("RESEARCH QUALITY & EVIDENCE AUDIT")

    st.caption(
        "Review documentation completeness, source records, "
        "confidence, and verification progress."
    )

    st.markdown("---")

    notes = get_research_notes()

    if not notes:
        st.warning(
            "No research records are available. "
            "Add findings in Intelligence Research first."
        )
        return

    df = pd.DataFrame(
        notes,
        columns=[
            "Record ID",
            "Executive ID",
            "Executive",
            "Research Category",
            "Finding",
            "Source Name",
            "Source URL",
            "Source Date",
            "Confidence",
            "Verification",
            "Created At"
        ]
    )

    # Normalize empty values for reliable checks.
    for column in [
        "Source Name",
        "Source URL",
        "Confidence",
        "Verification",
        "Executive",
        "Research Category"
    ]:
        df[column] = df[column].fillna("").astype(str)

    df["Documentation Score"] = df.apply(
        calculate_documentation_score,
        axis=1
    )

    df["Research Issues"] = df.apply(
        identify_research_issues,
        axis=1
    )

    df["Issue Count"] = df["Research Issues"].apply(len)

    # --------------------------------------------------
    # SUMMARY METRICS
    # --------------------------------------------------

    st.subheader("Research Quality Overview")

    total_records = len(df)

    verified_records = (
        df["Verification"] == "Verified"
    ).sum()

    missing_urls = (
        df["Source URL"].str.strip() == ""
    ).sum()

    incomplete_records = (
        df["Issue Count"] > 0
    ).sum()

    average_score = round(
        df["Documentation Score"].mean(),
        1
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Research Records", total_records)

    col2.metric(
        "Verified Records",
        int(verified_records)
    )

    col3.metric(
        "Missing Source URLs",
        int(missing_urls)
    )

    col4.metric(
        "Average Documentation Score",
        f"{average_score}/100"
    )

    st.markdown("---")

    # --------------------------------------------------
    # FILTERS
    # --------------------------------------------------

    st.subheader("Research Record Filters")

    col1, col2, col3 = st.columns(3)

    with col1:
        executive_filter = st.selectbox(
            "Executive",
            ["All"] + sorted(
                df["Executive"].unique().tolist()
            )
        )

    with col2:
        verification_filter = st.selectbox(
            "Verification Status",
            ["All"] + sorted(
                df["Verification"].unique().tolist()
            )
        )

    with col3:
        confidence_filter = st.selectbox(
            "Confidence Level",
            ["All"] + sorted(
                df["Confidence"].unique().tolist()
            )
        )

    filtered = df.copy()

    if executive_filter != "All":
        filtered = filtered[
            filtered["Executive"] == executive_filter
        ]

    if verification_filter != "All":
        filtered = filtered[
            filtered["Verification"] == verification_filter
        ]

    if confidence_filter != "All":
        filtered = filtered[
            filtered["Confidence"] == confidence_filter
        ]

    # --------------------------------------------------
    # DOCUMENTATION SCORE
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Documentation Completeness")

    st.caption(
        "Scoring: source name 15 points, source URL 30 points, "
        "verified status 35 points, and confidence 0–20 points. "
        "This is a documentation checklist, not a truth or reliability score."
    )

    score_table = filtered[
        [
            "Executive",
            "Research Category",
            "Documentation Score",
            "Confidence",
            "Verification"
        ]
    ].copy()

    st.dataframe(
        score_table,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # ISSUE DETECTION
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Records Requiring Attention")

    issues_df = filtered[
        filtered["Issue Count"] > 0
    ].copy()

    if not issues_df.empty:

        for _, record in issues_df.iterrows():

            with st.expander(
                f"{record['Executive']} — "
                f"{record['Research Category']} "
                f"(Record #{record['Record ID']})"
            ):

                st.write(record["Finding"])

                st.write(
                    "**Documentation Score:** "
                    f"{record['Documentation Score']}/100"
                )

                st.write("**Issues detected:**")

                for issue in record["Research Issues"]:
                    st.warning(issue)

                if record["Source URL"].strip():
                    st.markdown(
                        f"[Open recorded source]({record['Source URL']})"
                    )

    else:
        st.success(
            "No documentation issues were detected in the filtered records."
        )

    # --------------------------------------------------
    # EXPORT
    # --------------------------------------------------

    st.markdown("---")

    st.subheader("Export Audit Results")

    export_df = filtered.copy()

    export_df["Research Issues"] = export_df[
        "Research Issues"
    ].apply(lambda items: "; ".join(items))

    csv_data = export_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "DOWNLOAD RESEARCH AUDIT CSV",
        data=csv_data,
        file_name="alpha_research_quality_audit.csv",
        mime="text/csv",
        use_container_width=True
    )

