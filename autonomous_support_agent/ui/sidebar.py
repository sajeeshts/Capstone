"""
============================================================
ui/sidebar.py

Enterprise Sidebar

============================================================
"""

import streamlit as st

from config.settings import (
    APP_NAME,
    APP_VERSION,
    LLM_MODEL
)

from memory.memory_manager import MemoryManager


def render_sidebar():
    """
    Render the application sidebar.
    """

    # --------------------------------------------------
    # Use existing Memory Manager if available
    # --------------------------------------------------

    if (
        "dependencies" in st.session_state
        and st.session_state.dependencies is not None
    ):
        memory = st.session_state.dependencies.memory_manager
    else:
        memory = MemoryManager()

    st.sidebar.title("🤖 AI Support Agent")

    st.sidebar.caption(
        f"{APP_NAME} v{APP_VERSION}"
    )

    st.sidebar.divider()

    # --------------------------------------------------
    # System Status
    # --------------------------------------------------

    st.sidebar.subheader("Support details")

    st.sidebar.success("🟢 General Enquiries on Orders")

    st.sidebar.success("🟢 Return request")

    st.sidebar.success("🟢 Refund details")

    st.sidebar.success("🟢 Escalations")

    st.sidebar.success("🟢 Policy details")

    page = "Support Assistant"

    st.sidebar.divider()

    return page
