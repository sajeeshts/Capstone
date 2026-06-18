"""
==========================================================

Enterprise MCP Client

Generic MCP Client used by AI Agents

==========================================================
"""

import asyncio
from typing import Any

from fastmcp import Client

from config.logging_config import logger


class EnterpriseMCPClient:
    """
    Enterprise MCP Client
    """

    def __init__(
        self,
        server_url: str = "http://127.0.0.1:8000/mcp"
    ):

        self.server_url = server_url

        logger.info(
            f"MCP Client configured for {server_url}"
        )

    # --------------------------------------------------
    # Tool Mapping
    # --------------------------------------------------

    def _get_tool_name(
        self,
        service: str,
        action: str
    ) -> str:

        tool_map = {

            ("context", "build"): "build_context",

            ("order", "get"): "get_order",

            ("policy", "search"): "search_policy",

            ("memory", "get"): "get_customer_memory",

            ("recommendation", "get"): "get_recommendations"

        }

        return tool_map.get(
            (service, action),
            f"{service}_{action}"
        )

    # --------------------------------------------------
    # Async MCP Call
    # --------------------------------------------------

    async def call_tool(
        self,
        tool_name: str,
        arguments: dict
    ) -> Any:

        async with Client(self.server_url) as client:

            logger.info(
                f"Calling MCP Tool : {tool_name}"
            )

            result = await client.call_tool(
                tool_name,
                arguments
            )

            logger.info(
                f"MCP Tool Completed : {tool_name}"
            )

            # ----------------------------------------
            # Convert FastMCP result to Python object
            # ----------------------------------------

            if hasattr(result, "data"):
                return result.data

            if hasattr(result, "content"):

                content = result.content

                if isinstance(content, list):

                    if len(content) == 1:

                        item = content[0]

                        if hasattr(item, "text"):
                            return item.text

                return content

            return result

    # --------------------------------------------------
    # Synchronous Wrapper
    # --------------------------------------------------

    def call(
        self,
        service: str,
        action: str,
        arguments: dict
    ):

        tool_name = self._get_tool_name(
            service,
            action
        )

        try:

            loop = asyncio.get_running_loop()

            future = asyncio.run_coroutine_threadsafe(
                self.call_tool(
                    tool_name,
                    arguments
                ),
                loop
            )

            return future.result()

        except RuntimeError:

            return asyncio.run(

                self.call_tool(
                    tool_name,
                    arguments
                )

            )

    # --------------------------------------------------
    # List Registered Tools
    # --------------------------------------------------

    async def list_tools(self):

        async with Client(self.server_url) as client:

            return await client.list_tools()
