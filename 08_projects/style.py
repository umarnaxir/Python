# ==========================================
# LOAD THE DESIGN (CSS)
# ==========================================
# CSS decides how a page looks: colors, sizes and spacing.
# It lives in the styles folder, so our Python files stay clean.

from pathlib import Path

import streamlit as st

STYLES_FOLDER = Path(__file__).parent / "styles"


def load_css(*names):
    """Add CSS files to the page: load_css("common", "todo")"""
    for name in names:
        st.html(STYLES_FOLDER / f"{name}.css")
