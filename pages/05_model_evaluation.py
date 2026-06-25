"""Train and evaluate regression models."""

from pathlib import Path

import plotly.express as px
import streamlit as st

from src.core.session import init_session_state
from src.services.file_service import available_data_files, read_data_file
from src.services.model_service import train_and_evaluate_regressor
from src.ui.layout import render_empty_state, render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import t
from src.utils.paths import PROCESSED_DATA_DIR, ensure_project_dirs


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("model_evaluation"), t("model_evaluation_subtitle"))

data_files = available_data_files()
if not data_files:
    render_empty_state(t("no_datasets"), t("upload_prediction_first"))
    st.stop()

selected_path = st.selectbox(t("select_dataset"), data_files, format_func=lambda path: path.name)
df = read_data_file(selected_path)
numeric_columns = df.select_dtypes(include="number").columns.tolist()

if len(numeric_columns) < 2:
    st.info(t("need_two_numeric"))
    st.stop()

control_cols = st.columns([1, 1])
algorithm = control_cols[0].selectbox(t("machine_learning_algorithm"), ["catboost", "random forest"])
actual_col = control_cols[1].selectbox(t("actual_column"), numeric_columns)

feature_options = [column for column in numeric_columns if column != actual_col]
feature_cols = st.multiselect(
    t("prediction_evidence"),
    feature_options,
    default=feature_options[:1],
    help=t("prediction_evidence_help"),
)

settings_cols = st.columns([1, 1, 2])
test_size = settings_cols[0].slider(t("test_size"), min_value=0.1, max_value=0.5, value=0.2, step=0.05)
random_state = settings_cols[1].number_input(t("random_state"), min_value=0, value=42, step=1)

if not feature_cols:
    st.warning(t("select_prediction_evidence"))
    st.stop()

evaluation_key = {
    "dataset": selected_path.name,
    "algorithm": algorithm,
    "actual_col": actual_col,
    "feature_cols": feature_cols,
    "test_size": test_size,
    "random_state": int(random_state),
}

if st.button(t("run_model_evaluation"), type="primary"):
    try:
        result = train_and_evaluate_regressor(
            df=df,
            algorithm=algorithm,
            feature_cols=feature_cols,
            target_col=actual_col,
            test_size=test_size,
            random_state=int(random_state),
        )
    except (ImportError, ValueError) as error:
        st.error(str(error))
        st.stop()

    export_df = df.copy()
    export_df["predicted_value"] = result["full_predictions"]
    st.session_state.latest_model_evaluation = {
        "key": evaluation_key,
        "result": result,
        "export_df": export_df,
    }

latest = st.session_state.get("latest_model_evaluation")
if latest and latest.get("key") == evaluation_key:
    result = latest["result"]
    metrics = result["metrics"]
    if not metrics:
        st.warning(t("could_not_calculate"))
        st.stop()

    st.subheader(t("evaluation_metrics"))
    cols = st.columns(len(metrics))
    for column, (name, value) in zip(cols, metrics.items()):
        column.metric(name, f"{value:.4f}")

    st.caption(
        f"{t('valid_rows')}: {result['valid_rows']} | "
        f"{t('train_rows')}: {result['train_rows']} | "
        f"{t('test_rows')}: {result['test_rows']}"
    )

    plot_df = result["predictions"]
    fig = px.scatter(plot_df, x="actual", y="predicted", title=t("actual_vs_predicted"))
    fig.update_layout(height=520)
    st.plotly_chart(fig, use_container_width=True)

    feature_importance = result.get("feature_importance")
    if feature_importance is not None and not feature_importance.empty:
        st.subheader(t("feature_importance"))
        st.dataframe(feature_importance, use_container_width=True)

    with st.expander(t("prediction_preview"), expanded=False):
        st.dataframe(plot_df, use_container_width=True)

    st.divider()
    st.subheader(t("export_predictions"))
    export_cols = st.columns([2, 1])
    export_dir = export_cols[0].text_input(
        t("export_folder"),
        value=str(PROCESSED_DATA_DIR),
    )
    safe_algorithm = algorithm.replace(" ", "_")
    default_filename = f"{selected_path.stem}_{safe_algorithm}_predicted.xlsx"
    export_filename = export_cols[1].text_input(t("export_filename"), value=default_filename)

    if st.button(t("export_excel_with_predictions")):
        filename = export_filename.strip() or default_filename
        if not filename.lower().endswith(".xlsx"):
            filename = f"{filename}.xlsx"

        try:
            output_dir = Path(export_dir).expanduser()
            output_dir.mkdir(parents=True, exist_ok=True)
            output_path = output_dir / filename
            latest["export_df"].to_excel(output_path, index=False)
        except OSError as error:
            st.error(f"{t('export_failed')}: {error}")
        else:
            st.success(f"{t('exported')}: {output_path}")
