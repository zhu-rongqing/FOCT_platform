"""Create and view experiment metadata."""

import streamlit as st

from src.core.session import init_session_state
from src.services.experiment_service import create_experiment, experiments_dataframe
from src.services.file_service import available_data_files
from src.ui.layout import render_page_header
from src.ui.sidebar import render_sidebar
from src.utils.i18n import t
from src.utils.paths import ensure_project_dirs


ensure_project_dirs()
init_session_state()
render_sidebar()

render_page_header(t("experiment_management"), t("experiment_management_subtitle"))

data_files = available_data_files()
dataset_options = [""] + [path.name for path in data_files]

with st.form("create_experiment_form"):
    name = st.text_input(t("experiment_name"))
    dataset = st.selectbox(t("dataset"), dataset_options)
    model_name = st.text_input(t("model_name"))
    notes = st.text_area(t("notes"))
    submitted = st.form_submit_button(t("create_experiment"), type="primary")

if submitted:
    if not name.strip():
        st.error(t("experiment_name_required"))
    else:
        path = create_experiment(
            name=name.strip(),
            dataset=dataset or None,
            model_name=model_name.strip() or None,
            notes=notes.strip() or None,
        )
        st.session_state.current_experiment = path.stem
        st.success(f"{t('experiment_created')}: {path.name}")

st.divider()
st.subheader(t("experiment_records"))
experiments = experiments_dataframe()
if experiments.empty:
    st.info(t("no_experiment_records"))
else:
    st.dataframe(experiments, use_container_width=True)
