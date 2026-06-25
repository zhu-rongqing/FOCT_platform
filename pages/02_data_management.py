"""Upload, preview, and clean datasets."""

import streamlit as st

from src.core.session import init_session_state
from src.data.preprocessors.cleaning import drop_missing_rows, fill_missing_values, select_columns
from src.data.preprocessors.normalization import min_max_normalize, z_score_normalize
from src.services.analysis_service import data_quality_summary
from src.services.file_service import (
    available_data_files,
    persist_processed_data,
    persist_upload,
    read_data_file,
)
from src.ui.layout import render_empty_state, render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import localized_options, option_key, t
from src.utils.paths import ensure_project_dirs


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("data_management"), t("data_management_subtitle"))

uploaded_files = st.file_uploader(
    t("upload_data"),
    type=["csv", "xlsx", "xls", "json"],
    accept_multiple_files=True,
)

if uploaded_files:
    for uploaded_file in uploaded_files:
        saved_path = persist_upload(uploaded_file)
        st.success(f"{t('saved')} {saved_path.name}")

data_files = available_data_files()
if not data_files:
    render_empty_state(t("no_datasets_yet"), t("upload_to_begin"))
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

st.subheader(t("preview"))
st.dataframe(df.head(200), use_container_width=True)

with st.expander(t("column_quality"), expanded=False):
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

st.divider()
st.subheader(t("basic_cleaning"))

working_df = df.copy()
selected_columns = st.multiselect(t("keep_columns"), df.columns.tolist(), default=df.columns.tolist())
if selected_columns:
    working_df = select_columns(working_df, selected_columns)

missing_keys = ["keep_as_is", "drop_rows", "fill_mean", "fill_median", "fill_zero"]
missing_action_label = st.selectbox(t("missing_value_handling"), localized_options(missing_keys))
missing_action = option_key(missing_action_label, missing_keys)
if missing_action == "drop_rows":
    working_df = drop_missing_rows(working_df)
elif missing_action == "fill_mean":
    working_df = fill_missing_values(working_df, "mean")
elif missing_action == "fill_median":
    working_df = fill_missing_values(working_df, "median")
elif missing_action == "fill_zero":
    working_df = fill_missing_values(working_df, "zero")

numeric_columns = working_df.select_dtypes(include="number").columns.tolist()
normalization = st.selectbox(t("normalization"), [t("none"), "Min-Max", "Z-Score"])
normalize_columns = st.multiselect(t("normalize_numeric_columns"), numeric_columns, default=[])
if normalize_columns and normalization == "Min-Max":
    working_df = min_max_normalize(working_df, normalize_columns)
elif normalize_columns and normalization == "Z-Score":
    working_df = z_score_normalize(working_df, normalize_columns)

st.subheader(t("processed_preview"))
st.dataframe(working_df.head(200), use_container_width=True)

save_name = st.text_input(t("processed_dataset_name"), value=f"processed_{selected_path.stem}.csv")
if st.button(t("save_processed_dataset"), type="primary"):
    saved = persist_processed_data(working_df, save_name)
    st.success(f"{t('saved_processed_dataset')}: {saved.name}")
