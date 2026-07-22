"""
Utility Functions
"""

import pandas as pd


def validate_dataset(df):

    required = [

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

        "threat_level",

        "blocked",

        "error_code",

        "system_component"

    ]

    missing = [

        c

        for c in required

        if c not in df.columns

    ]

    return missing


# ----------------------------------------------------


def preprocess(df):

    original = df.copy()

    work = df.copy()

    if "suspicious_activity" in work.columns:

        work.drop(
            columns=["suspicious_activity"],
            inplace=True
        )

    work.drop(

        columns=[

            "user_id",

            "username",

            "ip_address"

        ],

        errors="ignore",

        inplace=True

    )

    work["timestamp"] = pd.to_datetime(

        work["timestamp"]

    )

    work["hour"] = work["timestamp"].dt.hour

    work["day"] = work["timestamp"].dt.day

    work["month"] = work["timestamp"].dt.month

    work["weekday"] = work["timestamp"].dt.weekday

    work.drop(

        columns=["timestamp"],

        inplace=True

    )

    return original, work


# ----------------------------------------------------


def risk_level(probability):

    if probability >= 0.85:

        return "🔴 Critical"

    elif probability >= 0.65:

        return "🟠 High"

    elif probability >= 0.40:

        return "🟡 Medium"

    else:

        return "🟢 Low"