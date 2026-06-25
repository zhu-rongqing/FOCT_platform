"""System settings and runtime paths."""

import streamlit as st

from src.core.session import init_session_state
from src.ui.layout import render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import t
from src.utils.paths import (
    GENERATED_REPORTS_DIR,
    PROCESSED_DATA_DIR,
    PROJECT_ROOT,
    RAW_DATA_DIR,
    EXPERIMENT_METADATA_DIR,
    ensure_project_dirs,
)


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("system_settings"), t("system_settings_subtitle"))

st.subheader(t("project_paths"))
st.dataframe(
    [
        {"name": "Project root", "path": str(PROJECT_ROOT)},
        {"name": "Raw data", "path": str(RAW_DATA_DIR)},
        {"name": "Processed data", "path": str(PROCESSED_DATA_DIR)},
        {"name": "Experiment metadata", "path": str(EXPERIMENT_METADATA_DIR)},
        {"name": "Generated reports", "path": str(GENERATED_REPORTS_DIR)},
    ],
    use_container_width=True,
)

st.subheader(t("session_state"))
st.json(
    {
        "current_dataset": st.session_state.get("current_dataset"),
        "current_experiment": st.session_state.get("current_experiment"),
        "last_chart_config": st.session_state.get("last_chart_config"),
    }
)
