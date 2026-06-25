"""
==========================================================
Enterprise Response Agent

Responsibilities

1. Generate customer response
2. Personalize response
3. Follow company policies
4. Follow previous learning
5. Follow recommendation
6. Use enterprise learning trends

==========================================================
"""

import json

from agents.llm import llm
from agents.prompts import RESPONSE_PROMPT

from config.logging_config import logger


class ResponseAgent:

    def execute(self, state):

        context = state.get("context", {})

        # -------------------------------------------------
        # Build complete context for LLM
        # -------------------------------------------------

        prompt_context = {

            "customer": context.get(
                "customer",
                {}
            ),

            "order": context.get(
                "order",
                {}
            ),

            "decision": state.get(
                "decision",
                "clarify"
            ),

            "decision_reason": state.get(
                "decision_reason",
                ""
            ),

            "recommendation": context.get(
                "recommendation",
                {}
            ),

            "previous_learning": context.get(
                "previous_learning",
                []
            ),

            "global_statistics": context.get(
                "global_statistics",
                {}
            ),

            "policies": context.get(
                "policy",
                context.get(
                    "policies",
                    []
                )
            ),
    
            "query": state.get(
                "query",
                ""
            )

        }

        logger.info(
            "Previous Learning Used : %d",
            len(
                prompt_context["previous_learning"]
            )
        )

        logger.info(
            "Recommendation : %s",
            prompt_context["recommendation"]
        )

        logger.info(
            "Global Statistics : %s",
            prompt_context["global_statistics"]
        )

        prompt = RESPONSE_PROMPT.format(

            context=json.dumps(

                prompt_context,

                indent=4,

                default=str

            )

        )

        try:

            result = llm.invoke(prompt)

            response = result.content.strip()

            if not response:

                response = (
                    "I'm sorry, but I couldn't generate "
                    "a response for your request."
                )

            state["response"] = response

        except Exception as ex:

            logger.exception(ex)

            decision = state.get(
                "decision",
                "clarify"
            )

            if decision == "resolve":

                state["response"] = (
                    "Your request has been processed successfully."
                )

            elif decision == "escalate":

                state["response"] = (
                    "Your request requires additional review. "
                    "Our support team has been notified and "
                    "will contact you shortly."
                )

            else:

                state["response"] = (
                    "Could you please provide a few more details "
                    "so I can assist you better?"
                )

        return state
