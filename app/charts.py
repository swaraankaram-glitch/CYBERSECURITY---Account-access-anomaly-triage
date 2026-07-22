"""
charts.py
Reusable Plotly chart functions for the SOC Dashboard.
"""

import plotly.express as px
import plotly.graph_objects as go


# ==========================================================
# RISK GAUGE
# ==========================================================

def risk_gauge(results):

    value = results["Suspicious Probability"].mean() * 100

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            title={"text": "Overall Risk"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#EF4444"},
                "steps": [
                    {"range": [0, 30], "color": "#22C55E"},
                    {"range": [30, 60], "color": "#FACC15"},
                    {"range": [60, 85], "color": "#F97316"},
                    {"range": [85, 100], "color": "#DC2626"},
                ],
            },
        )
    )

    fig.update_layout(height=320)

    return fig


# ==========================================================
# ATTACK DISTRIBUTION
# ==========================================================

def attack_distribution(results):

    counts = (
        results["Prediction"]
        .replace({0: "Normal", 1: "Suspicious"})
        .value_counts()
        .reset_index(name="Count")
    )

    counts.columns = ["Type", "Count"]

    fig = px.pie(
        counts,
        values="Count",
        names="Type",
        hole=0.45,
        title="Attack Distribution"
    )

    return fig


# ==========================================================
# DEVICE TYPES
# ==========================================================

def device_chart(results):

    df = (
        results["device_type"]
        .value_counts()
        .reset_index(name="Count")
    )

    df.columns = ["Device", "Count"]

    return px.bar(
        df,
        x="Device",
        y="Count",
        title="Device Types"
    )


# ==========================================================
# BROWSER USAGE
# ==========================================================

def browser_chart(results):

    df = (
        results["browser"]
        .value_counts()
        .reset_index(name="Count")
    )

    df.columns = ["Browser", "Count"]

    return px.bar(
        df,
        x="Browser",
        y="Count",
        title="Browser Usage"
    )


# ==========================================================
# LOGIN METHODS
# ==========================================================

def login_method_chart(results):

    df = (
        results["login_method"]
        .value_counts()
        .reset_index(name="Count")
    )

    df.columns = ["Method", "Count"]

    return px.bar(
        df,
        x="Method",
        y="Count",
        title="Login Methods"
    )


# ==========================================================
# TOP LOCATIONS
# ==========================================================

def location_chart(results):

    df = (
        results["location"]
        .value_counts()
        .head(10)
        .reset_index(name="Count")
    )

    df.columns = ["Location", "Count"]

    return px.bar(
        df,
        x="Location",
        y="Count",
        title="Top Login Locations"
    )


# ==========================================================
# THREAT LEVEL
# ==========================================================

def threat_histogram(results):

    return px.histogram(
        results,
        x="threat_level",
        color="Prediction",
        title="Threat Level Distribution"
    )


# ==========================================================
# TIMELINE
# ==========================================================

def timeline(results):

    temp = results.copy()

    temp["Event"] = range(1, len(temp) + 1)

    return px.line(
        temp,
        x="Event",
        y="Suspicious Probability",
        title="Threat Timeline"
    )


# ==========================================================
# HOURLY ACTIVITY
# ==========================================================

def hourly_activity(results):

    if "hour" not in results.columns:
        return None

    df = (
        results.groupby("hour")
        .size()
        .reset_index(name="Events")
    )

    return px.bar(
        df,
        x="hour",
        y="Events",
        title="Hourly Login Activity"
    )