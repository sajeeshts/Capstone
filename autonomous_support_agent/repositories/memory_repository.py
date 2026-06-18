"""
==========================================================
Memory Repository

Acts as the single gateway to all learning memories.

Always reloads the latest memory before serving requests
so AI agents can immediately use newly learned feedback.

==========================================================
"""

from memory.memory_manager import MemoryManager


class MemoryRepository:

    def __init__(self):

        self.memory = MemoryManager()

    # ---------------------------------------------------
    # Refresh Memory
    # ---------------------------------------------------

    def _refresh(self):
        """
        Reload all memory from disk so every request sees
        the latest customer learning.
        """

        self.memory = MemoryManager()

    # ---------------------------------------------------
    # Customer Memory
    # ---------------------------------------------------

    def customer(
        self,
        customer_id
    ):

        self._refresh()

        return self.memory.get_customer(
            customer_id
        )

    # ---------------------------------------------------
    # Previous Learning
    # ---------------------------------------------------

    def previous_learning(
        self,
        customer_id,
        query
    ):

        self._refresh()

        learning = self.memory.find_similar_learning(
            customer_id,
            query
        )

        return learning if learning else []

    # Backward compatibility

    def get_previous_learning(
        self,
        customer_id,
        query
    ):
        return self.previous_learning(
            customer_id,
            query
        )

    # ---------------------------------------------------
    # Global Statistics
    # ---------------------------------------------------

    def statistics(
        self,
        intent
    ):

        self._refresh()

        stats = self.memory.get_global_statistics(
            intent
        )

        if not stats:

            stats = {

                "total_cases": 0,

                "resolved": 0,

                "escalated": 0,

                "clarified": 0

            }

        return stats

    # Backward compatibility

    def get_statistics(
        self,
        intent
    ):
        return self.statistics(intent)

    def get_global_statistics(
        self,
        intent
    ):
        return self.statistics(intent)

    # ---------------------------------------------------
    # Recommendation
    # ---------------------------------------------------

    def recommendation(
        self,
        intent
    ):

        self._refresh()

        recommendation = self.memory.get_recommendation(
            intent
        )

        if not recommendation:

            recommendation = {}

        return {

            "recommendation": recommendation.get(
                "recommendation",
                ""
            ),

            "confidence": recommendation.get(
                "confidence",
                0.0
            ),

            "generated_from_cases": recommendation.get(
                "generated_from_cases",
                0
            ),

            "examples": recommendation.get(
                "examples",
                []
            ),

            "positive_feedback": recommendation.get(
                "positive_feedback",
                0
            ),

            "negative_feedback": recommendation.get(
                "negative_feedback",
                0
            ),

            "last_updated": recommendation.get(
                "last_updated",
                ""
            )

        }

    # Backward compatibility

    def get_recommendation(
        self,
        intent
    ):
        return self.recommendation(intent)
