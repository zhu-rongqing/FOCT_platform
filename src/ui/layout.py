"""Shared Streamlit layout helpers."""

import streamlit as st

from src.utils.i18n import (
    LANGUAGE_OPTIONS,
    ensure_language_widget_state,
    set_language_from_widget,
    t,
)


def render_language_selector() -> None:
    """Render a top-right language selector."""
    _, language_col = st.columns([3, 1])
    ensure_language_widget_state("language_selector")
    language_col.selectbox(
        f"{t('language')} / Language",
        options=list(LANGUAGE_OPTIONS.values()),
        key="language_selector",
        on_change=set_language_from_widget,
        args=("language_selector",),
    )


def render_page_header(title: str, subtitle: str | None = None) -> None:
    """Render a consistent page header."""
    st.title(title)
    if subtitle:
        st.caption(subtitle)


def render_empty_state(message: str, detail: str | None = None) -> None:
    """Render an informational empty state."""
    st.info(message)
    if detail:
        st.caption(detail)
