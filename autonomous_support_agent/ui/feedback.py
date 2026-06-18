"""
============================================================
ui/feedback.py
============================================================
"""

import streamlit as st


def render_feedback(result):
    """
    Display customer feedback after every AI response.

    Parameters
    ----------
    result : dict
        LangGraph final state.
    """

    if result is None:
        return

    st.markdown("---")
    st.subheader("📝 Customer Feedback")

    rating = st.radio(
        "Was this response helpful?",
        ["👍 Yes", "👎 No"],
        horizontal=True,
        key="feedback_rating"
    )

    comment = st.text_area(
        "Additional comments",
        key="feedback_comment"
    )

    if st.button(
        "Submit Feedback",
        key="submit_feedback"
    ):

        result["feedback_rating"] = rating
        result["feedback_comment"] = comment

        st.success("✅ Thank you for your feedback!")

        return rating, comment

    return None
