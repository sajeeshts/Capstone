"""
============================================================
ui/dashboard.py

Enterprise AI Dashboard

============================================================
"""

import streamlit as st

from memory.memory_manager import MemoryManager


def render_dashboard():
    """
    Render AI Support Dashboard
    """

    # --------------------------------------------------
    # Use existing Memory Manager
    # --------------------------------------------------

    if (
        "dependencies" in st.session_state
        and st.session_state.dependencies is not None
    ):
        memory = st.session_state.dependencies.memory_manager
    else:
        memory = MemoryManager()

    # --------------------------------------------------
    # Load Statistics
    # --------------------------------------------------

    try:
        stats = memory.get_statistics()
    except Exception:
        stats = {
            "customers": 0,
            "learning_categories": 0,
            "total_feedback": 0,
            "recommendations": 0
        }

    st.subheader("📊 AI Support Dashboard")

    st.markdown("---")

    # --------------------------------------------------
    # KPI Cards
    # --------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Customers",
            stats.get("customers", 0)
        )

    with col2:
        st.metric(
            "Learning Categories",
            stats.get("learning_categories", 0)
        )

    with col3:
        st.metric(
            "Total Feedback",
            stats.get("total_feedback", 0)
        )

    with col4:
        st.metric(
            "Recommendations",
            stats.get("recommendations", 0)
        )

    st.markdown("---")

    # --------------------------------------------------
    # Global Learning
    # --------------------------------------------------

    st.subheader("🌍 Global Learning")

    try:
        global_learning = memory.get_global_learning()
    except Exception:
        global_learning = {}

    if not global_learning:

        st.info(
            "No learning available yet."
        )

    else:

        for intent, info in global_learning.items():

            with st.expander(f"📌 {intent}"):

                st.write(
                    f"Occurrences : {info.get('count', 0)}"
                )

                feedback = info.get(
                    "feedback",
                    []
                )

                if feedback:

                    st.write("Recent Feedback")

                    for item in feedback[-5:]:

                        st.write(f"- {item}")

    st.markdown("---")

    # --------------------------------------------------
    # Recommendations
    # --------------------------------------------------

    st.subheader("💡 AI Recommendations")

    try:
        recommendations = memory.get_all_recommendations()
    except Exception:
        recommendations = {}

    if not recommendations:

        st.info(
            "No recommendations generated yet."
        )

    else:

        for intent, recommendation in recommendations.items():

            with st.container():

                st.markdown(
                    f"### {intent}"
                )

                st.success(
                    recommendation.get(
                        "recommendation",
                        "No recommendation"
                    )
                )

    st.markdown("---")

    # --------------------------------------------------
    # Recent Customer Learning
    # --------------------------------------------------

    st.subheader("🧠 Recent Learning")

    try:
        learning = memory.get_all_learning()
    except Exception:
        learning = {}

    if not learning:

        st.info(
            "No customer learning yet."
        )

    else:

        for customer, items in learning.items():

            with st.expander(customer):

                if isinstance(items, list):

                    for item in items[-3:]:

                        st.write(item)

                else:

                    st.write(items)
