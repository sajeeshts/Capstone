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

    st.markdown("""
    <h3 style="
        font-size:20px;
        font-weight:600;
        color:#1F2937;
        margin-bottom:12px;
    ">
    📝 Customer Feedback
    </h3>
    """, unsafe_allow_html=True)

    rating = st.radio(
        "Was this response helpful?",
        ["👍 Yes", "👎 No"],
        horizontal=True,
        key="feedback_rating"
    )

    comment = st.text_area(
        "Additional comments",
        placeholder="Share your feedback...",
        height=120,
        key="feedback_comment"
    )

    if st.button(
        "Submit Feedback",
        key="submit_feedback",
        use_container_width=True
    ):

        result["feedback_rating"] = rating
        result["feedback_comment"] = comment

        st.success("✅ Thank you for your feedback!")

        return rating, comment

    return None
