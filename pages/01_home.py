"""Home page for the FOCT platform."""

import streamlit as st

from src.core.app_state import get_platform_counts
from src.core.session import init_session_state
from src.ui.layout import render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import t
from src.utils.paths import ensure_project_dirs


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("home_title"), t("home_subtitle"))

counts = get_platform_counts()
cols = st.columns(3)
cols[0].metric(t("data_files"), counts["data_files"])
cols[1].metric(t("experiment_records"), counts["experiments"])
cols[2].metric(t("generated_reports"), counts["reports"])

st.divider()
st.subheader(t("main_workflow"))
st.markdown(t("home_workflow_steps"))
