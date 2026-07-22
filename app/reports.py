"""
reports.py
Generate reports and download files.
"""

import io
import pandas as pd
import streamlit as st


# ==========================================================
# EXECUTIVE SUMMARY
# ==========================================================

def executive_summary(results: pd.DataFrame):

    total = len(results)

    suspicious = int(results["Prediction"].sum())

    normal = total - suspicious

    suspicious_percent = (
        suspicious / total * 100
        if total > 0 else 0
    )

    avg_probability = (
        results["Suspicious Probability"]
        .mean()
        if total > 0 else 0
    )

    avg_threat = (
        results["threat_level"]
        .mean()
        if total > 0 else 0
    )

    highest_location = (
        results["location"].mode()[0]
        if total > 0 else "N/A"
    )

    highest_browser = (
        results["browser"].mode()[0]
        if total > 0 else "N/A"
    )

    highest_device = (
        results["device_type"].mode()[0]
        if total > 0 else "N/A"
    )

    st.subheader("📄 Executive Summary")

    st.markdown(f"""
### Authentication Overview

- **Total Authentication Events:** {total}
- **Normal Events:** {normal}
- **Suspicious Events:** {suspicious}
- **Suspicious Percentage:** {suspicious_percent:.2f}%

---

### Threat Analysis

- **Average Threat Level:** {avg_threat:.2f}
- **Average Suspicious Probability:** {avg_probability:.2%}

---

### Most Common Activity

- **Top Browser:** {highest_browser}
- **Top Device:** {highest_device}
- **Top Location:** {highest_location}

---

### Recommendations

- Investigate users with repeated failed logins.
- Review privileged accounts.
- Enable MFA where possible.
- Review logins from unusual locations.
- Monitor high-risk authentication attempts.
""")

# ==========================================================
# CSV DOWNLOAD
# ==========================================================

def download_csv(results: pd.DataFrame):

    csv = results.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name="soc_predictions.csv",
        mime="text/csv"
    )

# ==========================================================
# EXCEL DOWNLOAD
# ==========================================================

def download_excel(results: pd.DataFrame):

    output = io.BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        results.to_excel(
            writer,
            index=False,
            sheet_name="Predictions"
        )

    st.download_button(
        label="📊 Download Excel Report",
        data=output.getvalue(),
        file_name="soc_predictions.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# ==========================================================
# HIGH RISK EVENTS
# ==========================================================

def high_risk_report(results: pd.DataFrame):

    high = results[
        results["Suspicious Probability"] >= 0.80
    ]

    st.subheader("🚨 High Risk Authentication Events")

    if high.empty:

        st.success("No high-risk authentication events detected.")

        return

    st.dataframe(
        high,
        use_container_width=True,
        height=350
    )

# ==========================================================
# REPORT STATISTICS
# ==========================================================

def report_statistics(results: pd.DataFrame):

    st.subheader("📊 Report Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Events",
        len(results)
    )

    col2.metric(
        "Suspicious",
        int(results["Prediction"].sum())
    )

    col3.metric(
        "Average Risk",
        f"{results['Suspicious Probability'].mean():.2%}"
    )

    col4.metric(
        "Average Threat",
        round(results["threat_level"].mean(), 2)
    )