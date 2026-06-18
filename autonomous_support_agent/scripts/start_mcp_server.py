"""
==========================================================

Enterprise MCP Server

Purpose

- Starts the MCP Server
- Registers all enterprise tools
- Makes services available to AI Agents

Run

python scripts/start_mcp_server.py

==========================================================
"""

from config.logging_config import logger

from enterprise_mcp.server import EnterpriseMCPServer


def main():

    logger.info("=" * 60)
    logger.info("STARTING ENTERPRISE MCP SERVER")
    logger.info("=" * 60)

    server = EnterpriseMCPServer()

    server.register_services()

    logger.info("MCP Services Registered")

    server.run()


if __name__ == "__main__":

    main()
