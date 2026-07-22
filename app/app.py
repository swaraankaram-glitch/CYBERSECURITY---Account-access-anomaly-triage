"""
Cybersecurity SOC Dashboard
Main Streamlit Application
"""

import streamlit as st
import pandas as pd

from streamlit_autorefresh import st_autorefresh

# -------------------------------
# Local Modules
# -------------------------------

from config import (
    APP_TITLE,
    APP_SUBTITLE,
    DEMO_DATASET,
    REFRESH_INTERVAL
)

from styles import load_css

from utils import validate_dataset

from predict import predict_dataframe

from streaming import (
    initialize_stream,
    start_stream,
    pause_stream,
    resume_stream,
    reset_stream,
    stream_next_batch,
    get_live_results,
    stream_status
)

from filters import (
    sidebar_filters,
    apply_filters,
    search_user
)

from charts import (
    risk_gauge,
    attack_distribution,
    device_chart,
    browser_chart,
    login_method_chart,
    location_chart,
    threat_histogram,
    timeline,
    hourly_activity
)

from reports import (
    executive_summary,
    download_csv,
    download_excel,
    high_risk_report,
    report_statistics
)

# ======================================
# INITIALIZE
# ======================================

st.set_page_config(
    page_title="Cybersecurity SOC Dashboard",
    page_icon="🔐",
    layout="wide"
)

load_css()

initialize_stream()

# ======================================
# HEADER
# ======================================

st.title(APP_TITLE)

st.caption(APP_SUBTITLE)

# ======================================
# SIDEBAR
# ======================================

st.sidebar.title("🔐 SOC Dashboard")

page = st.sidebar.radio(

    "Navigation",

    [

        "🏠 Dashboard",

        "📊 Analytics",

        "🚨 Live Monitoring",

        "📄 Reports",

        "ℹ About"

    ]

)

mode = st.sidebar.radio(

    "Data Source",

    [

        "Upload CSV",

        "Live Demo"

    ]

)

# ======================================
# LOAD DATA
# ======================================

data = None

if mode == "Upload CSV":

    uploaded = st.file_uploader(

        "Upload Authentication CSV",

        type=["csv"]

    )

    if uploaded is not None:

        data = pd.read_csv(uploaded)

else:

    data = pd.read_csv(DEMO_DATASET)

# ======================================
# STOP IF NO DATA
# ======================================

if data is None:

    st.info("Upload a dataset to continue.")

    st.stop()

# ======================================
# VALIDATE
# ======================================

missing = validate_dataset(data)

if len(missing) > 0:

    st.error("Dataset validation failed.")

    st.write(missing)

    st.stop()

# ======================================
# LIVE MODE
# ======================================

if mode == "Live Demo":

    c1, c2, c3 = st.columns(3)

    if c1.button("▶ Start"):

        start_stream()

    if c2.button("⏸ Pause"):

        pause_stream()

    if c3.button("🔄 Reset"):

        reset_stream()

    status = stream_status(data)

    st.progress(

        status["processed"] /

        len(data)

    )

    if status["running"]:

        st_autorefresh(

            interval=REFRESH_INTERVAL,

            key="soc_refresh"

        )

        stream_next_batch(data)

    results = get_live_results()

else:

    results = predict_dataframe(data)

# ======================================
# FILTERS
# ======================================

if len(results) > 0:

    filters = sidebar_filters(results)

    results = apply_filters(

        results,

        filters

    )

    results = search_user(results)

# ==========================================================
# DASHBOARD PAGE
# ==========================================================

if page == "🏠 Dashboard":

    st.subheader("📊 Security Overview")

    if results.empty:
        st.warning("No data available.")
    else:

        col1, col2 = st.columns(2)

        with col1:
            st.plotly_chart(
                risk_gauge(results),
                use_container_width=True
            )

        with col2:
            st.plotly_chart(
                attack_distribution(results),
                use_container_width=True
            )

        report_statistics(results)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.plotly_chart(
                threat_histogram(results),
                use_container_width=True
            )

        with col2:
            chart = hourly_activity(results)

            if chart is not None:
                st.plotly_chart(
                    chart,
                    use_container_width=True
                )

# ==========================================================
# ANALYTICS PAGE
# ==========================================================

elif page == "📊 Analytics":

    st.subheader("📈 Authentication Analytics")

    if results.empty:
        st.warning("No data available.")
    else:

        c1, c2 = st.columns(2)

        with c1:
            st.plotly_chart(
                device_chart(results),
                use_container_width=True
            )

        with c2:
            st.plotly_chart(
                browser_chart(results),
                use_container_width=True
            )

        c3, c4 = st.columns(2)

        with c3:
            st.plotly_chart(
                login_method_chart(results),
                use_container_width=True
            )

        with c4:
            st.plotly_chart(
                location_chart(results),
                use_container_width=True
            )

        st.plotly_chart(
            timeline(results),
            use_container_width=True
        )

# ==========================================================
# LIVE MONITORING
# ==========================================================

elif page == "🚨 Live Monitoring":

    st.subheader("🚨 Security Operations Center")

    if results.empty:

        st.info("Monitoring has not started.")

    else:

        st.success("🟢 Monitoring Active")

        high_risk_report(results)

        st.subheader("📋 Recent Events")

        st.dataframe(
            results.tail(50),
            use_container_width=True,
            height=500
        )

# ==========================================================
# REPORTS
# ==========================================================

elif page == "📄 Reports":

    st.subheader("📄 Security Reports")

    if results.empty:

        st.warning("No data available.")

    else:

        executive_summary(results)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            download_csv(results)

        with col2:
            download_excel(results)

        st.divider()

        st.subheader("Complete Prediction Results")

        st.dataframe(
            results,
            use_container_width=True,
            height=500
        )

# ==========================================================
# ABOUT
# ==========================================================

elif page == "ℹ About":

    st.title("🔐 Cybersecurity SOC Dashboard")

    st.markdown("""
## Account Access Anomaly Triage

This application uses a Machine Learning model to identify
potentially suspicious authentication events from
authentication log data.

---

### Features

- Upload authentication log CSV
- Live Demo Mode
- ML-based anomaly detection
- Interactive Dashboard
- Risk Analysis
- Executive Reports
- Download Predictions

---

### Machine Learning

- Logistic Regression
- Scikit-Learn Pipeline

---

### Dataset

Authentication & Authorization Failures Dataset

---

### Developer

**Swara Ankaram**

MindForgeAI Internship 2026
""")

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "© 2026 Swara Ankaram | Cybersecurity Account Access Anomaly Triage Dashboard"
)