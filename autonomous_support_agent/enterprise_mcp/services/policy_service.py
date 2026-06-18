"""
==========================================================
Policy Service

Enterprise Policy MCP Service

==========================================================
"""

from repositories.policy_repository import PolicyRepository

from ..models import MCPResponse


class PolicyService:

    def __init__(self):

        self.repository = PolicyRepository()

    # -----------------------------------------------------
    # Direct methods used by FastMCP tools
    # -----------------------------------------------------

    def search(
        self,
        query: str,
        top_k: int = 3
    ):
        """
        Search enterprise policies.

        Used directly by FastMCP server.
        """
        return self.repository.search(
            query,
            top_k
        )

    # -----------------------------------------------------
    # Legacy MCP Request Handler
    # -----------------------------------------------------

    def handle(
        self,
        request
    ):

        if request.action == "search_policy":

            policies = self.search(

                request.payload["query"],

                request.payload.get(

                    "top_k",

                    3

                )

            )

            return MCPResponse(

                success=True,

                data=policies

            )

        return MCPResponse(

            success=False,

            data=None,

            message="Unknown Policy Action"

        )
