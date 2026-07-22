"""
Real-Time Streaming Engine
Simulates live authentication events.
"""

import pandas as pd
import streamlit as st

from config import STREAM_BATCH_SIZE
from predict import predict_dataframe


# ==========================================================
# INITIALIZE SESSION STATE
# ==========================================================

def initialize_stream():

    defaults = {

        "monitoring": False,

        "paused": False,

        "stream_index": 0,

        "live_results": pd.DataFrame(),

        "current_batch": pd.DataFrame(),

        "stream_complete": False

    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


# ==========================================================
# START STREAM
# ==========================================================

def start_stream():

    st.session_state.monitoring = True

    st.session_state.paused = False


# ==========================================================
# PAUSE STREAM
# ==========================================================

def pause_stream():

    st.session_state.paused = True


# ==========================================================
# RESUME STREAM
# ==========================================================

def resume_stream():

    st.session_state.paused = False


# ==========================================================
# RESET STREAM
# ==========================================================

def reset_stream():

    st.session_state.monitoring = False

    st.session_state.paused = False

    st.session_state.stream_index = 0

    st.session_state.live_results = pd.DataFrame()

    st.session_state.current_batch = pd.DataFrame()

    st.session_state.stream_complete = False


# ==========================================================
# STREAM NEXT BATCH
# ==========================================================

def stream_next_batch(dataset):

    if not st.session_state.monitoring:

        return

    if st.session_state.paused:

        return

    start = st.session_state.stream_index

    end = start + STREAM_BATCH_SIZE

    batch = dataset.iloc[start:end]

    if batch.empty:

        st.session_state.stream_complete = True

        st.session_state.monitoring = False

        return

    predicted = predict_dataframe(batch)

    st.session_state.current_batch = predicted

    if st.session_state.live_results.empty:

        st.session_state.live_results = predicted

    else:

        st.session_state.live_results = pd.concat(

            [

                st.session_state.live_results,

                predicted

            ],

            ignore_index=True

        )

    st.session_state.stream_index = end


# ==========================================================
# LIVE DATA
# ==========================================================

def get_live_results():

    return st.session_state.live_results


# ==========================================================
# CURRENT BATCH
# ==========================================================

def get_current_batch():

    return st.session_state.current_batch


# ==========================================================
# STREAM STATUS
# ==========================================================

def stream_status(dataset):

    processed = min(

        st.session_state.stream_index,

        len(dataset)

    )

    remaining = max(

        len(dataset) - processed,

        0

    )

    return {

        "processed": processed,

        "remaining": remaining,

        "completed": st.session_state.stream_complete,

        "running": st.session_state.monitoring,

        "paused": st.session_state.paused

    }


# ==========================================================
# HIGH RISK EVENTS
# ==========================================================

def latest_alerts(limit=10):

    if st.session_state.live_results.empty:

        return pd.DataFrame()

    alerts = st.session_state.live_results[

        st.session_state.live_results[
            "Suspicious Probability"
        ] >= 0.80

    ]

    return alerts.sort_values(

        "Suspicious Probability",

        ascending=False

    ).head(limit)