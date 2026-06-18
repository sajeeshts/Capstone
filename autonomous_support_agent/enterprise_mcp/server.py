"""
==========================================================

Enterprise MCP Server

Enterprise AI Support Agent MCP Server

Responsibilities
----------------
1. Register enterprise tools
2. Expose tools over HTTP
3. Serve AI Agents

==========================================================
"""

from fastmcp import FastMCP

from config.logging_config import logger

from enterprise_mcp.services.order_service import OrderService
from enterprise_mcp.services.policy_service import PolicyService
from enterprise_mcp.services.memory_service import MemoryService
from enterprise_mcp.services.recommendation_service import (
    RecommendationService,
)


class EnterpriseMCPServer:
    """
    Enterprise MCP Server
    """

    def __init__(self):

        self.mcp = FastMCP("Enterprise Support Agent")

        logger.info("FastMCP initialized")

    # ----------------------------------------------------
    # Register MCP Tools
    # ----------------------------------------------------

    def register_services(self):

        order_service = OrderService()
        policy_service = PolicyService()
        memory_service = MemoryService()
        recommendation_service = RecommendationService()

        # ------------------------------------------------
        # Order Lookup
        # ------------------------------------------------

        @self.mcp.tool()
        def get_order(order_id: str):
            return order_service.get_order(order_id)

        # ------------------------------------------------
        # Policy Search
        # ------------------------------------------------

        @self.mcp.tool()
        def search_policy(query: str):
            return policy_service.search(query)

        # ------------------------------------------------
        # Customer Memory
        # ------------------------------------------------

        @self.mcp.tool()
        def get_customer_memory(customer_id: str):
            return memory_service.get_customer_memory(
                customer_id
            )

        # ------------------------------------------------
        # Previous Learning
        # ------------------------------------------------

        @self.mcp.tool()
        def get_previous_learning(
            customer_id: str,
            query: str
        ):
            return memory_service.get_previous_learning(
                customer_id,
                query
            )

        # ------------------------------------------------
        # Global Statistics
        # ------------------------------------------------

        @self.mcp.tool()
        def get_global_statistics(intent: str):

            if hasattr(memory_service, "get_global_statistics"):
                return memory_service.get_global_statistics(intent)

            return memory_service.get_statistics(intent)

        # ------------------------------------------------
        # Recommendation
        # ------------------------------------------------

        @self.mcp.tool()
        def get_recommendations(intent: str):

            if hasattr(memory_service, "get_recommendation"):
                return memory_service.get_recommendation(intent)

            return recommendation_service.get(intent)

        # ------------------------------------------------
        # Enterprise Context Builder
        # ------------------------------------------------

        @self.mcp.tool()
        def build_context(
            customer_id: str,
            order_id: str,
            query: str,
            intent: str,
        ):
            """
            Build complete enterprise context.
            """

            customer = memory_service.get_customer_memory(
                customer_id
            )

            order = order_service.get_order(
                order_id
            )

            policy = policy_service.search(
                query
            )

            previous_learning = (
                memory_service.get_previous_learning(
                    customer_id,
                    query
                )
            )

            if hasattr(memory_service, "get_global_statistics"):

                global_statistics = (
                    memory_service.get_global_statistics(
                        intent
                    )
                )

            else:

                global_statistics = (
                    memory_service.get_statistics(
                        intent
                    )
                )

            if hasattr(memory_service, "get_recommendation"):

                recommendation = (
                    memory_service.get_recommendation(
                        intent
                    )
                )

            else:

                recommendation = (
                    recommendation_service.get(
                        intent
                    )
                )

            logger.info(
                "Previous learning retrieved: %s",
                len(previous_learning)
                if isinstance(previous_learning, list)
                else 0
            )

            logger.info(
                "Recommendation retrieved."
            )

            return {

                "customer": customer,

                "order": order,

                "policy": policy,

                "previous_learning": previous_learning,

                "global_statistics": global_statistics,

                "recommendation": recommendation,

                "query": query,

                "intent": intent,

            }

        logger.info("All MCP tools registered.")

    # ----------------------------------------------------
    # Run Server
    # ----------------------------------------------------

    def run(self):

        logger.info("=" * 60)
        logger.info("Starting Enterprise MCP Server")
        logger.info("URL : http://127.0.0.1:8000")
        logger.info("=" * 60)

        self.mcp.run(
            transport="streamable-http",
            host="127.0.0.1",
            port=8000,
            show_banner=True,
        )
