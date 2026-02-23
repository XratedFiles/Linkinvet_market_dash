"""Streamlit entrypoint for LinkinVet market dashboard."""
from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="LinkinVet | Market Dashboard",
    page_icon="🩺",
    layout="wide",
)

st.title("LinkinVet market dashboard")
st.caption(
    "All charts and tables read from the unified facts table in data/facts.csv. "
    "No numbers are hardcoded in the UI."
)

st.markdown(
    """
    Use the sidebar to navigate:
    - Market Structure
    - Comparative
    - Model (coming)
    - Simulation (coming)

    If you see validation warnings, update `data/facts.csv` to match the required schema.
    """
)