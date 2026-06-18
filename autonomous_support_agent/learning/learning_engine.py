"""
==========================================================
Learning Engine

Central brain of the self-improving system.

Responsibilities
----------------
1. Analyze customer feedback
2. Update customer memory
3. Store customer learning
4. Update enterprise learning
5. Generate recommendations
6. Improve future AI decisions

==========================================================
"""

from memory.memory_manager import MemoryManager

from utils.logger import log_info


class LearningEngine:

    def __init__(self, memory_manager=None):

        self.memory = memory_manager or MemoryManager()

    # -----------------------------------------------------
    # Main Learning Pipeline
    # -----------------------------------------------------

    def learn(
        self,
        customer_id: str,
        state: dict,
        feedback: dict
    ):
        """
        Learn from one completed customer interaction.

        Parameters
        ----------
        customer_id : str

        state : LangGraph final state

        feedback : {
            "rating": "Positive"/"Negative",
            "comment": "...."
        }
        """

        order_id = state.get("order_id", "")

        intent = state.get("intent", "General Query")

        query = state.get("query", "")

        ai_decision = state.get("decision", "resolve")

        feedback_rating = feedback.get("rating", "Positive")

        feedback_comment = feedback.get("comment", "")

        # ---------------------------------------------
        # Determine correct decision
        # ---------------------------------------------

        correct_decision = self.determine_decision(
            ai_decision,
            feedback_rating,
            feedback_comment
        )

        learning_reason = self.generate_reason(
            ai_decision,
            correct_decision,
            feedback_comment
        )

        # ---------------------------------------------
        # Customer Memory
        # ---------------------------------------------

        self.memory.increment_interaction(customer_id)

        if feedback_rating.lower() in ["negative", "no"]:

            self.memory.increment_complaint(customer_id)

        self.memory.update_feedback(
            customer_id,
            feedback_rating,
            feedback_comment
        )

        self.memory.update_last_order(
            customer_id,
            order_id
        )

        # ---------------------------------------------
        # Learning Memory
        # ---------------------------------------------

        self.memory.add_learning(
            customer_id=customer_id,
            order_id=order_id,
            query=query,
            ai_decision=ai_decision,
            correct_decision=correct_decision,
            feedback_rating=feedback_rating,
            feedback=feedback_comment,
            learning_reason=learning_reason,
            final_resolution=correct_decision
        )

        # ---------------------------------------------
        # Global Learning
        # ---------------------------------------------

        self.memory.update_global_learning(
            intent=intent,
            decision=correct_decision,
            feedback_rating=feedback_rating,
            feedback=feedback_comment
        )

        # ---------------------------------------------
        # Recommendation
        # ---------------------------------------------

        stats = self.memory.get_global_statistics(intent)

        recommendation = self.memory.generate_global_recommendation(
            intent
        )

        total_cases = stats.get("total_cases", 0)

        confidence = 0.0

        if total_cases > 0:

            confidence = max(

                stats.get("resolved", 0),

                stats.get("escalated", 0)

            ) / total_cases

        self.memory.update_recommendation(

            intent=intent,

            recommendation=recommendation,

            confidence=confidence,

            total_cases=total_cases,

            example={

                "query": query,

                "decision": correct_decision,

                "feedback": feedback_comment

            }

        )

        log_info(
            f"Learning completed for customer {customer_id}"
        )

        return recommendation

    # -----------------------------------------------------
    # Determine Correct Decision
    # -----------------------------------------------------

    def determine_decision(

        self,

        ai_decision,

        feedback_rating,

        feedback

    ):

        if feedback_rating.lower() in [

            "positive",

            "yes"

        ]:

            return ai_decision

        feedback = feedback.lower()

        escalation_keywords = [

            "manager",

            "human",

            "refund",

            "damage",

            "broken",

            "replace",

            "inspection",

            "wrong item"

        ]

        for word in escalation_keywords:

            if word in feedback:

                return "escalate"

        return "resolve"

    # -----------------------------------------------------
    # Generate Learning Reason
    # -----------------------------------------------------

    def generate_reason(

        self,

        ai_decision,

        correct_decision,

        feedback

    ):

        if ai_decision == correct_decision:

            return "Customer confirmed the AI decision."

        return (

            f"Customer feedback ('{feedback}') "

            f"suggests future cases should "

            f"use '{correct_decision}'."

        )
