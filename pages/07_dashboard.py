"""Overview dashboard."""

import streamlit as st

from src.core.app_state import get_platform_counts
from src.core.session import init_session_state
from src.services.experiment_service import experiments_dataframe
from src.services.file_service import available_data_files, read_data_file
from src.ui.layout import render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import t
from src.utils.paths import ensure_project_dirs


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("dashboard"), t("dashboard_subtitle"))

counts = get_platform_counts()
cols = st.columns(3)
cols[0].metric(t("data_files"), counts["data_files"])
cols[1].metric(t("experiment_records"), counts["experiments"])
cols[2].metric(t("generated_reports"), counts["reports"])

left, right = st.columns(2)

with left:
    st.subheader(t("recent_data_files"))
    data_files = available_data_files()
    if data_files:
        st.dataframe(
            [{"name": path.name, "folder": path.parent.name, "size_kb": round(path.stat().st_size / 1024, 2)} for path in data_files[:10]],
            use_container_width=True,
        )
        first_df = read_data_file(data_files[0])
        st.caption(f"{t('latest_dataset_shape')}: {first_df.shape[0]} x {first_df.shape[1]}")
    else:
        st.info(t("no_datasets_yet"))

with right:
    st.subheader(t("recent_experiments"))
    experiments = experiments_dataframe()
    if experiments.empty:
        st.info(t("no_experiment_records"))
    else:
        st.dataframe(experiments.head(10), use_container_width=True)

st.divider()
st.subheader(t("last_chart_selection"))
last_chart = st.session_state.get("last_chart_config")
if last_chart:
    st.json(last_chart)
else:
    st.info(t("no_chart_configured"))
