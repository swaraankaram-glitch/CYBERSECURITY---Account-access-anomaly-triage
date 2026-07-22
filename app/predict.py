"""
Prediction Engine
Loads the trained model and performs anomaly prediction.
"""

import joblib
import pandas as pd
import streamlit as st

from config import MODEL_PATH
from utils import preprocess


# ==========================================================
# LOAD MODEL
# ==========================================================

@st.cache_resource
def load_model():
    """
    Load the trained Scikit-learn pipeline.
    Cached so it is loaded only once.
    """
    return joblib.load(MODEL_PATH)


# ==========================================================
# PREDICT DATAFRAME
# ==========================================================

def predict_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Predict suspicious activity for an entire dataframe.
    """

    model = load_model()

    original, features = preprocess(df)

    predictions = model.predict(features)

    probabilities = model.predict_proba(features)[:, 1]

    original["Prediction"] = predictions

    original["Suspicious Probability"] = probabilities.round(4)

    original["Risk Level"] = original[
        "Suspicious Probability"
    ].apply(get_risk_label)

    return original


# ==========================================================
# PREDICT SINGLE EVENT
# ==========================================================

def predict_single(event: pd.DataFrame):
    """
    Predict one authentication event.
    """

    model = load_model()

    _, features = preprocess(event)

    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0][1]

    return prediction, probability


# ==========================================================
# RISK LABEL
# ==========================================================

def get_risk_label(probability: float):

    if probability >= 0.90:
        return "🔴 Critical"

    elif probability >= 0.75:
        return "🟠 High"

    elif probability >= 0.50:
        return "🟡 Medium"

    else:
        return "🟢 Low"


# ==========================================================
# SUMMARY
# ==========================================================

def prediction_summary(results: pd.DataFrame):

    total = len(results)

    suspicious = int(results["Prediction"].sum())

    normal = total - suspicious

    avg_probability = (
        results["Suspicious Probability"]
        .mean()
        .round(3)
    )

    avg_threat = (
        results["threat_level"]
        .mean()
        .round(2)
    )

    return {
        "total": total,
        "suspicious": suspicious,
        "normal": normal,
        "avg_probability": avg_probability,
        "avg_threat": avg_threat
    }


# ==========================================================
# TOP ALERTS
# ==========================================================

def top_alerts(results, n=20):

    return results.sort_values(
        "Suspicious Probability",
        ascending=False
    ).head(n)