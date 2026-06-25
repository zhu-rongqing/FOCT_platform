"""Interactive 2D line charts."""

import streamlit as st

from src.core.session import init_session_state
from src.services.analysis_service import suggested_chart_columns
from src.services.file_service import available_data_files, read_data_file
from src.ui.components.charts import render_plotly_chart
from src.ui.layout import render_empty_state, render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import t
from src.utils.paths import ensure_project_dirs
from src.visualization.chart_config import LineChartConfig
from src.visualization.line_chart import create_line_chart


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("line_charts"), t("line_charts_subtitle"))

data_files = available_data_files()
if not data_files:
    render_empty_state(t("no_datasets"), t("upload_data_first"))
    st.stop()

selected_path = st.selectbox(t("select_dataset"), data_files, format_func=lambda path: path.name)
st.session_state.current_dataset = selected_path.name
df = read_data_file(selected_path)

x_options, y_options = suggested_chart_columns(df)
if not x_options or not y_options:
    st.info(t("not_enough_columns"))
    st.stop()

control_cols = st.columns([1, 1])
x_column = control_cols[0].selectbox(t("x_axis"), x_options)
y_columns = control_cols[1].multiselect(t("y_axis"), y_options, default=y_options[:1])

title = st.text_input(t("chart_title"), value=f"{selected_path.stem}: {', '.join(y_columns) if y_columns else t('line_chart')}")
show_markers = st.checkbox(t("show_markers"), value=False)

if not y_columns:
    st.warning(t("select_y_column"))
    st.stop()

config = LineChartConfig(
    x_column=x_column,
    y_columns=y_columns,
    title=title,
    group_column=None,
    show_markers=show_markers,
)

st.session_state.last_chart_config = {
    "dataset": selected_path.name,
    "x_column": x_column,
    "y_columns": y_columns,
    "title": title,
}

fig = create_line_chart(df, config)
render_plotly_chart(fig)

with st.expander(t("chart_data_preview"), expanded=False):
    preview_columns = [x_column] + y_columns
    if config.group_column:
        preview_columns.append(config.group_column)
    st.dataframe(df[preview_columns].head(500), use_container_width=True)
