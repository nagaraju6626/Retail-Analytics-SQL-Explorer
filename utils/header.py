"""Reusable application header shared by every analytics page."""
from pathlib import Path

import streamlit as st

from utils.data_loader import filter_data, load_data


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def page_header(title: str, subtitle: str) -> None:
    """Render the shared page heading and download action for the active filters."""
    data = load_data(PROJECT_ROOT / "dataset" / "cleaned_retail_data.csv")
    filters = st.session_state.get("filters")
    if filters:
        data = filter_data(data, filters)

    left, right = st.columns([5, 1])
    with left:
        # Add internal left padding and a small top padding so the header block moves downward.
        st.markdown(
            f"<div class='page-heading' style='padding-left:28px;padding-top:24px;'><h1><span>☰</span>{title}</h1><p>{subtitle}</p></div>",
            unsafe_allow_html=True,
        )
    with right:
        # Match the header top offset so the download button stays vertically aligned with the title.
        st.markdown("<div style='padding-top:24px'></div>", unsafe_allow_html=True)
        st.download_button(
            "⇩  Download Report",
            data.to_csv(index=False).encode("utf-8"),
            "filtered_retail_sales.csv",
            "text/csv",
            use_container_width=True,
        )
