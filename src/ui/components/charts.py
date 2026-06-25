"""Streamlit chart components."""

import streamlit as st


def render_plotly_chart(fig) -> None:
    """Render a Plotly chart using full width."""
    st.plotly_chart(fig, use_container_width=True)
