"""Basic data analysis page."""

import streamlit as st

from src.core.session import init_session_state
from src.services.analysis_service import data_quality_summary, describe_numeric_data
from src.services.file_service import available_data_files, read_data_file
from src.ui.layout import render_empty_state, render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import t
from src.utils.paths import ensure_project_dirs


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("data_analysis"), t("data_analysis_subtitle"))

data_files = available_data_files()
if not data_files:
    render_empty_state(t("no_datasets"), t("upload_data_first"))
    st.stop()

selected_path = st.selectbox(t("select_dataset"), data_files, format_func=lambda path: path.name)
st.session_state.current_dataset = selected_path.name
df = read_data_file(selected_path)
summary = data_quality_summary(df)

cols = st.columns(4)
cols[0].metric(t("rows"), summary["rows"])
cols[1].metric(t("columns"), summary["columns"])
cols[2].metric(t("missing_cells"), summary["missing_cells"])
cols[3].metric(t("duplicate_rows"), summary["duplicate_rows"])

tab_preview, tab_columns, tab_stats = st.tabs([t("preview"), t("columns"), t("numeric_stats")])

with tab_preview:
    st.dataframe(df.head(500), use_container_width=True)

with tab_columns:
    st.dataframe(
        [
            {
                "column": column,
                "type": summary["column_types"][column],
                "missing": summary["missing_by_column"][column],
            }
            for column in df.columns
        ],
        use_container_width=True,
    )

with tab_stats:
    stats = describe_numeric_data(df)
    if stats.empty:
        st.info(t("no_numeric_columns"))
    else:
        st.dataframe(stats, use_container_width=True)
