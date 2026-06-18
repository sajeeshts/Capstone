"""
==========================================================
Recommendation MCP Service

Provides enterprise recommendations.

Supports:
1. Direct FastMCP tool invocation
2. Legacy MCPRequest-based invocation

==========================================================
"""

from repositories.memory_repository import MemoryRepository

from ..models import MCPResponse


class RecommendationService:

    def __init__(self):

        self.repository = MemoryRepository()

    # -----------------------------------------------------
    # Direct method used by FastMCP tools
    # -----------------------------------------------------

    def get(self, intent: str):
        """
        Returns the enterprise recommendation for an intent.

        Used directly by FastMCP Server.
        """

        return self.repository.recommendation(intent)

    # -----------------------------------------------------
    # Legacy MCP Request Handler
    # -----------------------------------------------------

    def handle(self, request):

        if request.action == "recommendation":

            recommendation = self.get(

                request.payload["intent"]

            )

            return MCPResponse(

                success=True,

                data=recommendation

            )

        return MCPResponse(

            success=False,

            data=None,

            message="Unknown Recommendation Action"

        )
