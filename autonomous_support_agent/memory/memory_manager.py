"""
==========================================================
Memory Manager

Facade over all memory modules.

Every LangGraph agent should use this class instead of
directly interacting with individual memory components.

==========================================================
"""

from memory.customer_memory import CustomerMemory
from memory.learning_memory import LearningMemory
from memory.global_memory import GlobalMemory
from memory.recommendation_memory import RecommendationMemory


class MemoryManager:

    def __init__(self):

        self.refresh()

    # =====================================================
    # Refresh Memory
    # =====================================================

    def refresh(self):
        """
        Reload all memory from disk so every agent
        always uses the latest feedback.
        """

        self.customer = CustomerMemory()
        self.learning = LearningMemory()
        self.global_memory = GlobalMemory()
        self.recommendation = RecommendationMemory()

    # =====================================================
    # Customer Memory
    # =====================================================

    def get_customer(
        self,
        customer_id
    ):

        self.refresh()

        return self.customer.get_customer(
            customer_id
        )

    # Backward compatibility

    def get_customer_memory(
        self,
        customer_id
    ):
        return self.get_customer(customer_id)

    def increment_interaction(
        self,
        customer_id
    ):

        self.refresh()

        self.customer.increment_interactions(
            customer_id
        )

    def increment_complaint(
        self,
        customer_id
    ):

        self.refresh()

        self.customer.increment_complaints(
            customer_id
        )

    def update_feedback(

        self,

        customer_id,

        rating,

        feedback,

        intent=""

    ):

        self.refresh()

        self.customer.update_feedback(

            customer_id,

            rating,

            feedback,

            intent

        )

    def save_feedback(

        self,

        customer_id,

        intent,

        rating,

        comment

    ):

        self.refresh()

        self.customer.save_feedback(

            customer_id=customer_id,

            intent=intent,

            rating=rating,

            comment=comment

        )

    def get_feedback_history(

        self,

        customer_id

    ):

        self.refresh()

        history = self.customer.get_feedback_history(
            customer_id
        )

        return history or []

    def update_last_order(

        self,

        customer_id,

        order_id

    ):

        self.refresh()

        self.customer.update_last_order(

            customer_id,

            order_id

        )

    # =====================================================
    # Learning Memory
    # =====================================================

    def add_learning(

        self,

        customer_id,

        order_id,

        query,

        ai_decision,

        correct_decision,

        feedback_rating,

        feedback,

        learning_reason,

        final_resolution

    ):

        self.refresh()

        self.learning.add_learning(

            customer_id,

            order_id,

            query,

            ai_decision,

            correct_decision,

            feedback_rating,

            feedback,

            learning_reason,

            final_resolution

        )

    def find_similar_learning(

        self,

        customer_id,

        query

    ):

        self.refresh()

        learning = self.learning.find_similar_learning(

            customer_id,

            query

        )

        return learning or []

    # Backward compatibility

    def get_previous_learning(

        self,

        customer_id,

        query

    ):

        return self.find_similar_learning(

            customer_id,

            query

        )

    # =====================================================
    # Global Learning
    # =====================================================

    def update_global_learning(

        self,

        intent,

        decision,

        feedback_rating,

        feedback

    ):

        self.refresh()

        self.global_memory.update_learning(

            intent,

            decision,

            feedback_rating,

            feedback

        )

    def get_global_statistics(

        self,

        intent

    ):

        self.refresh()

        stats = self.global_memory.get_statistics(
            intent
        )

        return stats or {

            "resolved": 0,

            "escalated": 0,

            "total_cases": 0

        }

    # Backward compatibility

    def get_statistics(

        self,

        intent

    ):

        return self.get_global_statistics(
            intent
        )

    def generate_global_recommendation(

        self,

        intent

    ):

        self.refresh()

        recommendation = (
            self.global_memory.generate_recommendation(
                intent
            )
        )

        return recommendation or ""

    # Backward compatibility

    def generate_recommendation(

        self,

        intent

    ):

        return self.generate_global_recommendation(
            intent
        )

    # =====================================================
    # Recommendation Memory
    # =====================================================

    def update_recommendation(

        self,

        intent,

        recommendation,

        confidence,

        total_cases,

        example

    ):

        self.refresh()

        self.recommendation.update_recommendation(

            intent,

            recommendation,

            confidence,

            total_cases,

            example

        )

    def get_recommendation(

        self,

        intent

    ):

        self.refresh()

        recommendation = (
            self.recommendation.get_recommendation(
                intent
            )
        )

        if recommendation is None:

            return {

                "recommendation": "",

                "confidence": 0.0,

                "generated_from_cases": 0,

                "examples": [],

                "positive_feedback": 0,

                "negative_feedback": 0,

                "last_updated": ""

            }

        return recommendation

    # Backward compatibility

    def get_recommendations(

        self,

        intent

    ):

        return self.get_recommendation(
            intent
        )
