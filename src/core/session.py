"""Shared session-state setup for Streamlit pages."""

import streamlit as st


DEFAULT_SESSION_STATE = {
    "language": "zh",
    "current_dataset": None,
    "current_experiment": None,
    "last_dataframe_name": None,
    "last_chart_config": None,
    "latest_model_evaluation": None,
}


def init_session_state() -> None:
    """Initialize all shared keys used across pages."""
    for key, value in DEFAULT_SESSION_STATE.items():
        if key not in st.session_state:
            st.session_state[key] = value
