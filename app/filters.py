"""
filters.py
Dashboard filtering functions.
"""

import streamlit as st
import pandas as pd


# ==========================================================
# SIDEBAR FILTERS
# ==========================================================

def sidebar_filters(df: pd.DataFrame):

    st.sidebar.header("🔍 Dashboard Filters")

    # ------------------------------------------------------
    # Device
    # ------------------------------------------------------

    devices = ["All"] + sorted(df["device_type"].dropna().unique().tolist())

    selected_device = st.sidebar.selectbox(
        "Device Type",
        devices
    )

    # ------------------------------------------------------
    # Browser
    # ------------------------------------------------------

    browsers = ["All"] + sorted(df["browser"].dropna().unique().tolist())

    selected_browser = st.sidebar.selectbox(
        "Browser",
        browsers
    )

    # ------------------------------------------------------
    # Login Method
    # ------------------------------------------------------

    methods = ["All"] + sorted(df["login_method"].dropna().unique().tolist())

    selected_method = st.sidebar.selectbox(
        "Login Method",
        methods
    )

    # ------------------------------------------------------
    # Location
    # ------------------------------------------------------

    locations = ["All"] + sorted(df["location"].dropna().unique().tolist())

    selected_location = st.sidebar.selectbox(
        "Location",
        locations
    )

    # ------------------------------------------------------
    # Role
    # ------------------------------------------------------

    roles = ["All"] + sorted(df["role"].dropna().unique().tolist())

    selected_role = st.sidebar.selectbox(
        "Role",
        roles
    )

    # ------------------------------------------------------
    # Risk Level
    # ------------------------------------------------------

    risks = [
        "All",
        "🟢 Low",
        "🟡 Medium",
        "🟠 High",
        "🔴 Critical"
    ]

    selected_risk = st.sidebar.selectbox(
        "Risk Level",
        risks
    )

    return {
        "device": selected_device,
        "browser": selected_browser,
        "method": selected_method,
        "location": selected_location,
        "role": selected_role,
        "risk": selected_risk
    }


# ==========================================================
# APPLY FILTERS
# ==========================================================

def apply_filters(df: pd.DataFrame, filters: dict):

    filtered = df.copy()

    if filters["device"] != "All":
        filtered = filtered[
            filtered["device_type"] == filters["device"]
        ]

    if filters["browser"] != "All":
        filtered = filtered[
            filtered["browser"] == filters["browser"]
        ]

    if filters["method"] != "All":
        filtered = filtered[
            filtered["login_method"] == filters["method"]
        ]

    if filters["location"] != "All":
        filtered = filtered[
            filtered["location"] == filters["location"]
        ]

    if filters["role"] != "All":
        filtered = filtered[
            filtered["role"] == filters["role"]
        ]

    if filters["risk"] != "All":
        filtered = filtered[
            filtered["Risk Level"] == filters["risk"]
        ]

    return filtered


# ==========================================================
# SEARCH USER
# ==========================================================

def search_user(df):

    search = st.sidebar.text_input(
        "🔎 Search Username"
    )

    if search:

        df = df[
            df["username"]
            .astype(str)
            .str.contains(search, case=False)
        ]

    return df