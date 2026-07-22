"""
Dashboard Components
"""

import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from predict import prediction_summary


# ==========================================================
# KPI CARDS
# ==========================================================

def show_kpis(results):

    summary = prediction_summary(results)

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Total Events",
        summary["total"]
    )

    c2.metric(
        "Suspicious",
        summary["suspicious"]
    )

    c3.metric(
        "Normal",
        summary["normal"]
    )

    c4.metric(
        "Avg Threat",
        summary["avg_threat"]
    )

    c5.metric(
        "Avg Probability",
        summary["avg_probability"]
    )


# ==========================================================
# RISK GAUGE
# ==========================================================

def risk_gauge(results):

    value = (
        results["Suspicious Probability"]
        .mean()*100
    )

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=value,

            title={"text":"Overall Risk"},

            gauge={

                "axis":{"range":[0,100]},

                "bar":{"color":"red"},

                "steps":[

                    {"range":[0,40],"color":"green"},

                    {"range":[40,70],"color":"orange"},

                    {"range":[70,100],"color":"red"}

                ]

            }

        )

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================================
# PIE CHART
# ==========================================================

def suspicious_pie(results):

    counts = (
        results["Prediction"]
        .value_counts()
        .rename({
            False:"Normal",
            True:"Suspicious"
        })
    )

    fig = px.pie(

        values=counts.values,

        names=counts.index,

        title="Attack Distribution"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================================
# THREAT HISTOGRAM
# ==========================================================

def threat_histogram(results):

    fig = px.histogram(

        results,

        x="threat_level",

        color="Prediction",

        title="Threat Level Distribution"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================================
# DEVICE DISTRIBUTION
# ==========================================================

def device_chart(results):

    fig = px.bar(

        results["device_type"]

        .value_counts()

        .reset_index(),

        x="device_type",

        y="count",

        title="Device Types"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# BROWSER DISTRIBUTION
# ==========================================================

def browser_chart(results):

    fig = px.bar(

        results["browser"]

        .value_counts()

        .reset_index(),

        x="browser",

        y="count",

        title="Browser Usage"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# LOGIN METHOD
# ==========================================================

def login_chart(results):

    fig = px.bar(

        results["login_method"]

        .value_counts()

        .reset_index(),

        x="login_method",

        y="count",

        title="Login Methods"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

# ==========================================================
# TOP LOCATIONS
# ==========================================================

def location_chart(results):

    locations = (
        results["location"]
        .value_counts()
        .head(10)
        .reset_index(name="count")
    )

    locations.columns = ["Location", "Count"]

    fig = px.bar(
        locations,
        x="Location",
        y="Count",
        title="Top Login Locations"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================================
# TOP USERS
# ==========================================================

def top_users(results):

    if "username" not in results.columns:
        return

    users = (
        results.sort_values(
            "Suspicious Probability",
            ascending=False
        )
        .head(10)
    )

    st.subheader("🚨 Highest Risk Users")

    st.dataframe(
        users[
            [
                "username",
                "location",
                "device_type",
                "browser",
                "Suspicious Probability",
                "Risk Level"
            ]
        ],
        use_container_width=True
    )


# ==========================================================
# LIVE ALERTS
# ==========================================================

def live_alerts(results):

    alerts = results[
        results["Suspicious Probability"] >= 0.80
    ].sort_values(
        "Suspicious Probability",
        ascending=False
    )

    st.subheader("🚨 Live Alerts")

    if alerts.empty:

        st.success("No high-risk events detected.")

        return

    st.dataframe(

        alerts[
            [
                "username",
                "location",
                "device_type",
                "browser",
                "threat_level",
                "Suspicious Probability",
                "Risk Level"
            ]
        ].head(20),

        use_container_width=True

    )


# ==========================================================
# LIVE EVENT FEED
# ==========================================================

def event_feed(results):

    st.subheader("📋 Live Event Feed")

    latest = results.tail(25)

    st.dataframe(

        latest[
            [
                "timestamp",
                "username",
                "device_type",
                "browser",
                "login_method",
                "Prediction",
                "Risk Level"
            ]
        ],

        use_container_width=True,

        height=400

    )


# ==========================================================
# THREAT TIMELINE
# ==========================================================

def threat_timeline(results):

    timeline = results.copy()

    timeline["Event"] = range(
        1,
        len(timeline) + 1
    )

    fig = px.line(

        timeline,

        x="Event",

        y="Suspicious Probability",

        title="Threat Timeline"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# EXECUTIVE INSIGHTS
# ==========================================================

def executive_summary(results):

    total = len(results)

    suspicious = int(results["Prediction"].sum())

    percent = round(

        suspicious / total * 100,

        2

    )

    common_browser = (

        results["browser"]

        .mode()[0]

    )

    common_device = (

        results["device_type"]

        .mode()[0]

    )

    common_location = (

        results["location"]

        .mode()[0]

    )

    avg_threat = round(

        results["threat_level"]

        .mean(),

        2

    )

    st.subheader("🤖 Executive Summary")

    st.info(f"""
**Authentication Events:** {total}

**Suspicious Events:** {suspicious} ({percent}%)

**Average Threat Level:** {avg_threat}

**Most Common Browser:** {common_browser}

**Most Common Device:** {common_device}

**Most Active Location:** {common_location}

### Recommendations

• Investigate users with repeated failed login attempts.

• Review critical alerts immediately.

• Enforce MFA where possible.

• Monitor unusual login locations.

• Review privileged accounts regularly.
""")

# ==========================================================
# DOWNLOAD BUTTON
# ==========================================================

def download_predictions(results):

    csv = results.to_csv(index=False).encode("utf-8")

    st.download_button(

        label="📥 Download Predictions",

        data=csv,

        file_name="predictions.csv",

        mime="text/csv"

    )