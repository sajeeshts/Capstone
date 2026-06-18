"""
==========================================================

Enterprise Feedback Agent

Responsibilities

1. Analyze customer feedback
2. Produce structured learning
3. Prepare feedback for Learning Agent

==========================================================
"""

import json

from agents.llm import llm
from agents.prompts import FEEDBACK_PROMPT

from utils.logger import log_info


class FeedbackAgent:

    def execute(self, state):
        """
        Analyze feedback already collected from the UI.
        """

        rating = state.get(
            "feedback_rating",
            ""
        ).strip().lower()

        comments = state.get(
            "feedback_comment",
            ""
        ).strip()

        # Backward compatibility
        state["feedback"] = comments

        # ---------------------------------------
        # No feedback submitted yet
        # ---------------------------------------

        if not rating:

            state["feedback_analysis"] = {}

            log_info(
                "No customer feedback submitted."
            )

            return state

        # ---------------------------------------
        # Build prompt
        # ---------------------------------------

        prompt = FEEDBACK_PROMPT.format(

            rating=rating,

            feedback=comments,

            decision=state.get(
                "decision",
                "Unknown"
            )

        )

        try:

            result = llm.invoke(prompt)

            analysis = json.loads(
                result.content
            )

            state["feedback_analysis"] = {

                "correct_decision": analysis.get(
                    "correct_decision",
                    state.get(
                        "decision",
                        "resolve"
                    )
                ),

                "learning_reason": analysis.get(
                    "learning_reason",
                    comments
                ),

                "confidence": analysis.get(
                    "confidence",
                    0.5
                )

            }

            log_info(
                "Feedback analyzed successfully."
            )

        except Exception as ex:

            log_info(
                f"Feedback analysis failed: {ex}"
            )

            state["feedback_analysis"] = {

                "correct_decision": state.get(
                    "decision",
                    "resolve"
                ),

                "learning_reason": comments
                if comments
                else "No comments provided.",

                "confidence": 0.5

            }

        return state
