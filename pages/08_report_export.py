"""Export reports and summaries."""

import streamlit as st

from src.core.session import init_session_state
from src.services.analysis_service import data_quality_summary
from src.services.file_service import available_data_files, read_data_file
from src.services.report_service import export_html_report, export_summary_csv
from src.ui.layout import render_empty_state, render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import t
from src.utils.paths import GENERATED_REPORTS_DIR, ensure_project_dirs, list_files


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("report_export"), t("report_export_subtitle"))

data_files = available_data_files()
if not data_files:
    render_empty_state(t("no_datasets"), t("upload_before_export"))
    st.stop()

selected_path = st.selectbox(t("select_dataset"), data_files, format_func=lambda path: path.name)
df = read_data_file(selected_path)
summary = data_quality_summary(df)

st.subheader(t("summary_to_export"))
summary_for_display = {
    "dataset": selected_path.name,
    "rows": summary["rows"],
    "columns": summary["columns"],
    "missing_cells": summary["missing_cells"],
    "duplicate_rows": summary["duplicate_rows"],
}
st.json(summary_for_display)

col_a, col_b = st.columns(2)
if col_a.button(t("export_summary_csv"), type="primary"):
    path = export_summary_csv(summary_for_display, f"{selected_path.stem}_summary")
    st.success(f"{t('exported')}: {path.name}")

if col_b.button(t("export_html_report")):
    path = export_html_report(
        title=f"FOCT Report - {selected_path.name}",
        sections={
            "Dataset": selected_path.name,
            "Shape": f"{summary['rows']} rows x {summary['columns']} columns",
            "Quality": f"{summary['missing_cells']} missing cells, {summary['duplicate_rows']} duplicate rows",
            "Last Chart": str(st.session_state.get("last_chart_config") or t("no_chart_configured")),
        },
    )
    st.success(f"{t('exported')}: {path.name}")

st.divider()
st.subheader(t("generated_reports"))
reports = list_files(GENERATED_REPORTS_DIR, (".html", ".csv", ".xlsx"))
if reports:
    st.dataframe(
        [{"name": path.name, "size_kb": round(path.stat().st_size / 1024, 2), "path": str(path)} for path in reports],
        use_container_width=True,
    )
else:
    st.info(t("no_reports_generated"))
