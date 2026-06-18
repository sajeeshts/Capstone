"""
==========================================================

Enterprise Learning Agent

Responsibilities

1. Receive structured feedback
2. Invoke Learning Engine
3. Return updated state

==========================================================
"""

from learning.learning_engine import LearningEngine


class LearningAgent:

    def __init__(self, learning_engine=None):
        """
        Initialize LearningAgent.
        """

        self.engine = learning_engine or LearningEngine()

    # -----------------------------------------------------
    # Execute Learning
    # -----------------------------------------------------

    def execute(self, state):
        """
        Execute the learning pipeline using the
        complete LangGraph state.
        """

        # ---------------------------------------------
        # Build feedback dictionary
        # ---------------------------------------------

        feedback = {

            "rating": state.get(
                "feedback_rating",
                "Positive"
            ),

            "comment": state.get(
                "feedback_comment",
                state.get(
                    "feedback",
                    ""
                )
            )

        }

        # ---------------------------------------------
        # Invoke Learning Engine
        # ---------------------------------------------

        recommendation = self.engine.learn(

            customer_id=state["customer_id"],

            state=state,

            feedback=feedback

        )

        # ---------------------------------------------
        # Update workflow state
        # ---------------------------------------------

        state["recommendation_generated"] = recommendation

        state["learning_completed"] = True

        return state
