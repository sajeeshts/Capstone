"""
==========================================================

Intent & Context Agent

Responsibilities
----------------
1. Detect customer intent
2. Build enterprise context using MCP
3. Fallback to local memory if MCP fails
4. Always load the latest learning

==========================================================
"""

import json

from agents.llm import llm
from agents.prompts import INTENT_PROMPT

from config.logging_config import logger
from memory.memory_manager import MemoryManager


class IntentContextAgent:

    def __init__(self, mcp_client):

        self.mcp = mcp_client
        self.memory = MemoryManager()

    # --------------------------------------------------
    # Execute
    # --------------------------------------------------

    def execute(self, state):

        # ----------------------------------------------
        # Refresh latest memory (if supported)
        # ----------------------------------------------

        if hasattr(self.memory, "refresh"):
            self.memory.refresh()

        # ----------------------------------------------
        # Intent Detection
        # ----------------------------------------------

        prompt = INTENT_PROMPT.format(
            query=state["query"]
        )

        try:

            result = llm.invoke(prompt)

            intent_result = json.loads(result.content)

            state["intent"] = intent_result.get(
                "intent",
                "General Query"
            )

            state["intent_confidence"] = intent_result.get(
                "confidence",
                0.0
            )

        except Exception as ex:

            logger.exception(ex)

            state["intent"] = "General Query"

            state["intent_confidence"] = 0.0

        # ----------------------------------------------
        # Build Enterprise Context via MCP
        # ----------------------------------------------

        context = {}

        try:

            context = self.mcp.call(

                "context",

                "build",

                {

                    "customer_id": state["customer_id"],

                    "order_id": state["order_id"],

                    "query": state["query"],

                    "intent": state["intent"]

                }

            )

        except Exception as ex:

            logger.warning(
                f"MCP unavailable. Using local memory. {ex}"
            )

        if not isinstance(context, dict):

            context = {}

        # ----------------------------------------------
        # Customer
        # ----------------------------------------------

        if not context.get("customer"):

            context["customer"] = self.memory.get_customer(
                state["customer_id"]
            )

        # ----------------------------------------------
        # Previous Learning
        # ----------------------------------------------

        if not context.get("previous_learning"):

            learning = self.memory.find_similar_learning(
                state["customer_id"],
                state["query"]
            )

            context["previous_learning"] = learning or []

        # ----------------------------------------------
        # Recommendation
        # ----------------------------------------------

        if not context.get("recommendation"):

            recommendation = self.memory.get_recommendation(
                state["intent"]
            )

            context["recommendation"] = recommendation or {}

        # ----------------------------------------------
        # Global Statistics
        # ----------------------------------------------

        if not context.get("global_statistics"):

            stats = self.memory.get_global_statistics(
                state["intent"]
            )

            context["global_statistics"] = stats or {}

        # ----------------------------------------------
        # Normalize Context
        # ----------------------------------------------

        context["customer"] = context.get("customer") or {}

        context["order"] = context.get("order") or {}

        context["policy"] = context.get("policy") or []

        context["previous_learning"] = (
            context.get("previous_learning") or []
        )

        context["recommendation"] = (
            context.get("recommendation") or {}
        )

        context["global_statistics"] = (
            context.get("global_statistics") or {}
        )

        context["query"] = state["query"]

        context["intent"] = state["intent"]

        state["context"] = context

        # ----------------------------------------------
        # Logging
        # ----------------------------------------------

        logger.info(
            f"Intent detected : {state['intent']}"
        )

        logger.info(
            f"Previous Learning Retrieved : "
            f"{len(context['previous_learning'])}"
        )

        logger.info(
            f"Recommendation Retrieved : "
            f"{context['recommendation']}"
        )

        logger.info(
            f"Global Statistics : "
            f"{context['global_statistics']}"
        )

        return state
