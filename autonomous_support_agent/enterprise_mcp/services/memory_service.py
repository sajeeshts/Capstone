"""
==========================================================
Memory MCP Service

Provides enterprise access to AI memory.

==========================================================
"""

from repositories.memory_repository import MemoryRepository

from ..models import MCPResponse


class MemoryService:

    def __init__(self):

        self.repository = MemoryRepository()

    # -----------------------------------------------------
    # Customer Memory
    # -----------------------------------------------------

    def get_customer_memory(
        self,
        customer_id: str
    ):
        """
        Return customer profile memory.
        """

        return self.repository.customer(
            customer_id
        )

    # -----------------------------------------------------
    # Previous Learning
    # -----------------------------------------------------

    def get_previous_learning(
        self,
        customer_id: str,
        query: str
    ):
        """
        Return similar historical learnings.
        """

        return self.repository.previous_learning(
            customer_id,
            query
        )

    # -----------------------------------------------------
    # Global Statistics
    # -----------------------------------------------------

    def get_statistics(
        self,
        intent: str
    ):
        """
        Return global learning statistics.
        """

        return self.repository.statistics(
            intent
        )

    # -----------------------------------------------------
    # Backward Compatibility
    # -----------------------------------------------------

    def get_global_statistics(
        self,
        intent: str
    ):
        """
        Alias for get_statistics().
        Used by Enterprise MCP Server.
        """

        return self.get_statistics(
            intent
        )

    # -----------------------------------------------------
    # Recommendation
    # -----------------------------------------------------

    def get_recommendation(
        self,
        intent: str
    ):
        """
        Return enterprise recommendation.
        """

        return self.repository.recommendation(
            intent
        )

    # -----------------------------------------------------
    # Backward Compatibility
    # -----------------------------------------------------

    def get_recommendations(
        self,
        intent: str
    ):
        """
        Alias for get_recommendation().
        """

        return self.get_recommendation(
            intent
        )

    # -----------------------------------------------------
    # Generic Handler
    # -----------------------------------------------------

    def handle(
        self,
        request
    ):

        # --------------------------------------------
        # Customer Memory
        # --------------------------------------------

        if request.action == "customer":

            return MCPResponse(

                success=True,

                data=self.get_customer_memory(
                    request.payload["customer_id"]
                )

            )

        # --------------------------------------------
        # Previous Learning
        # --------------------------------------------

        if request.action == "previous_learning":

            return MCPResponse(

                success=True,

                data=self.get_previous_learning(

                    request.payload["customer_id"],

                    request.payload["query"]

                )

            )

        # --------------------------------------------
        # Statistics
        # --------------------------------------------

        if request.action == "statistics":

            return MCPResponse(

                success=True,

                data=self.get_statistics(
                    request.payload["intent"]
                )

            )

        # --------------------------------------------
        # Recommendation
        # --------------------------------------------

        if request.action == "recommendation":

            return MCPResponse(

                success=True,

                data=self.get_recommendation(
                    request.payload["intent"]
                )

            )

        return MCPResponse(

            success=False,

            data=None,

            message="Unknown Memory Action"

        )
