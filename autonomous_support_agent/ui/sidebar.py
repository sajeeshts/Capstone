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

    st.sidebar.subheader("System Status")

    st.sidebar.success("🟢 AI Agent Running")

    st.sidebar.info(f"LLM : {LLM_MODEL}")

    st.sidebar.info("Memory : Active")

    st.sidebar.info("Knowledge : FAISS + Enterprise MCP")

    st.sidebar.info("Workflow : LangGraph")

    st.sidebar.divider()

    # --------------------------------------------------
    # Customer Statistics
    # --------------------------------------------------

    st.sidebar.subheader("Memory Statistics")

    try:
        customer_memory = memory.get_customer_memory()

        if isinstance(customer_memory, dict):
            total_customers = len(customer_memory)
        else:
            total_customers = 0

    except Exception:
        total_customers = 0

    try:
        global_learning = memory.get_global_learning()

        if isinstance(global_learning, dict):
            learning_categories = len(global_learning)
        else:
            learning_categories = 0

    except Exception:
        learning_categories = 0

    st.sidebar.metric(
        label="Customer Memory",
        value=total_customers
    )

    st.sidebar.metric(
        label="Learning Categories",
        value=learning_categories
    )

    st.sidebar.divider()

    # --------------------------------------------------
    # Navigation
    # --------------------------------------------------

    st.sidebar.subheader("Navigation")

    page = st.sidebar.radio(
        "",
        [
            "Support Assistant",
            "Learning Dashboard",
            "Knowledge Base",
            "Settings"
        ]
    )

    st.sidebar.divider()

    # --------------------------------------------------
    # Session Controls
    # --------------------------------------------------

    st.sidebar.subheader("Session")

    if st.sidebar.button(
        "🗑 Clear Conversation",
        use_container_width=True
    ):

        if "conversation" in st.session_state:
            st.session_state.conversation = []

        if "last_state" in st.session_state:
            st.session_state.last_state = None

        st.sidebar.success(
            "Conversation cleared."
        )

    if st.sidebar.button(
        "♻ Reset Session",
        use_container_width=True
    ):

        st.session_state.clear()

        st.sidebar.success(
            "Session reset."
        )

        st.rerun()

    st.sidebar.divider()

    st.sidebar.caption(
        "Enterprise Autonomous AI Support Agent"
    )

    return page
