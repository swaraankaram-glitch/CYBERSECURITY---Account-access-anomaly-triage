from pathlib import Path
import pandas as pd
import joblib
import streamlit as st

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="CYBERSECURITY - Account Access Anomaly Triage",
    page_icon="🔐",
    layout="wide"
)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("🔐 Project Information")

st.sidebar.markdown("""
### CYBERSECURITY
**Account Access Anomaly Triage**

Machine Learning model to identify login events that may require investigation.

### Model
- Logistic Regression
- Scikit-learn Pipeline

### Dataset
Authentication & Authorization Failures Dataset

### Developer
Swara Ankaram

---
This application is intended for educational purposes.
""")

# --------------------------------------------------
# Title
# --------------------------------------------------

st.title("🔐 CYBERSECURITY - Account Access Anomaly Triage")

st.markdown(
    "Upload authentication log data to identify login events that may require investigation."
)

# --------------------------------------------------
# Load Model
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "anomaly_model.pkl"

try:
    model = joblib.load(MODEL_PATH)
    st.success("✅ Model loaded successfully!")
except Exception as e:
    st.error(f"Unable to load model: {e}")
    st.stop()

# --------------------------------------------------
# Upload CSV
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "📂 Upload Authentication Log CSV",
    type=["csv"],
    help="Upload the authentication log dataset in CSV format."
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # --------------------------------------------------
    # Validate Columns
    # --------------------------------------------------

    required_columns = [
        "timestamp",
        "user_id",
        "username",
        "ip_address",
        "device_type",
        "os_type",
        "browser",
        "location",
        "login_method",
        "success",
        "failure_reason",
        "auth_type",
        "account_status",
        "failed_attempts",
        "mfa_enabled",
        "token_expired",
        "session_duration",
        "password_age_days",
        "role",
        "privilege_level",
        "blocked",
        "error_code",
        "system_component"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        st.error("❌ Invalid dataset!")
        st.write("Missing columns:")
        st.write(missing)
        st.stop()

    # --------------------------------------------------
    # Show Uploaded Data
    # --------------------------------------------------

    st.subheader("Uploaded Dataset")
    st.dataframe(df.head(), use_container_width=True)

    # --------------------------------------------------
    # Remove Target (if present)
    # --------------------------------------------------

    if "suspicious_activity" in df.columns:
        df = df.drop(columns=["suspicious_activity"])

    # --------------------------------------------------
    # Remove Identifier Columns
    # --------------------------------------------------

    identifier_columns = [
        "user_id",
        "username",
        "ip_address"
    ]

    df = df.drop(columns=identifier_columns, errors="ignore")

    # --------------------------------------------------
    # Feature Engineering
    # --------------------------------------------------

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    df["hour"] = df["timestamp"].dt.hour
    df["day"] = df["timestamp"].dt.day
    df["month"] = df["timestamp"].dt.month
    df["weekday"] = df["timestamp"].dt.weekday

    df = df.drop(columns=["timestamp"])

    # --------------------------------------------------
    # Prediction
    # --------------------------------------------------

    with st.spinner("Running anomaly detection..."):
        predictions = model.predict(df)
        probabilities = model.predict_proba(df)[:, 1]

    # --------------------------------------------------
    # Results
    # --------------------------------------------------

    results = df.copy()

    results["Prediction"] = predictions
    results["Suspicious Probability"] = probabilities.round(4)

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------

    st.subheader("Prediction Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Events", len(results))
    c2.metric("Suspicious", int(results["Prediction"].sum()))
    c3.metric("Normal", len(results) - int(results["Prediction"].sum()))

    # --------------------------------------------------
    # Charts
    # --------------------------------------------------

    st.subheader("Prediction Distribution")
    st.bar_chart(results["Prediction"].value_counts())

    st.subheader("Suspicious Probability")
    st.line_chart(results["Suspicious Probability"])

    # --------------------------------------------------
    # Results Table
    # --------------------------------------------------

    st.subheader("Prediction Results")

    st.dataframe(
        results,
        use_container_width=True,
        height=500
    )

    # --------------------------------------------------
    # Download Predictions
    # --------------------------------------------------

    csv = results.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Predictions",
        data=csv,
        file_name="predictions.csv",
        mime="text/csv"
    )

# --------------------------------------------------
# Limitation Notice
# --------------------------------------------------

st.warning("""
### ⚠ Limitation Notice

This machine learning model is intended only as a decision-support tool.

It should assist cybersecurity analysts rather than replace human investigation.

The model was trained on a synthetic authentication dataset and may not fully represent real-world enterprise environments.

Predictions should always be reviewed by qualified security personnel before taking action.
""")