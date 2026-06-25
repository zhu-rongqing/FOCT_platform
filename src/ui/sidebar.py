"""Shared sidebar rendering."""

import streamlit as st

from src.utils.i18n import t


def render_sidebar() -> None:
    """Render common sidebar context."""
    with st.sidebar:
        st.title("FOCT")
        st.caption(t("app_subtitle"))
        st.divider()
        st.write(f"{t('dataset')}:", st.session_state.get("current_dataset") or t("not_selected"))
        st.write(f"{t('experiment')}:", st.session_state.get("current_experiment") or t("not_selected"))
