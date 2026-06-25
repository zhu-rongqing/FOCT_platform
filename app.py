"""Main entry point for the FOCT Streamlit platform."""

import streamlit as st

from src.core.session import init_session_state
from src.ui.layout import render_language_selector
from src.utils.i18n import t
from src.utils.paths import ensure_project_dirs


APP_TITLE = "FOCT Platform"


def build_navigation():
    """Build localized Streamlit navigation."""
    return st.navigation(
        [
            st.Page("pages/01_home.py", title=t("nav_home"), icon="🏠"),
            st.Page("pages/02_data_management.py", title=t("nav_data_management"), icon="📁"),
            st.Page("pages/03_experiment_management.py", title=t("nav_experiment_management"), icon="🧪"),
            st.Page("pages/04_data_analysis.py", title=t("nav_data_analysis"), icon="🔎"),
            st.Page("pages/05_model_evaluation.py", title=t("nav_model_evaluation"), icon="🎯"),
            st.Page("pages/06_line_charts.py", title=t("nav_line_charts"), icon="📈"),
            st.Page("pages/07_dashboard.py", title=t("nav_dashboard"), icon="📊"),
            st.Page("pages/08_report_export.py", title=t("nav_report_export"), icon="📄"),
            st.Page("pages/09_system_settings.py", title=t("nav_system_settings"), icon="⚙️"),
        ]
    )


def main() -> None:
    """Configure and run the Streamlit application."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    ensure_project_dirs()
    init_session_state()
    render_language_selector()
    page = build_navigation()
    page.run()


if __name__ == "__main__":
    main()
