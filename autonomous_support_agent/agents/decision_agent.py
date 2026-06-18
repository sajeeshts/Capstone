"""
==========================================================
Decision Agent

Enterprise AI Decision Agent

Responsibilities

1. Analyze complete enterprise context
2. Decide whether to:
   - Resolve
   - Escalate
   - Clarify
3. Use customer memory, previous learning,
   enterprise recommendations and policies.

==========================================================
"""

import json

from agents.llm import llm
from agents.prompts import DECISION_PROMPT


class DecisionAgent:

    def execute(self, state):

        context = state.get("context", {})

        # ------------------------------------------
        # Build Context sent to LLM
        # ------------------------------------------

        prompt_context = {

            "customer": context.get(
                "customer",
                {}
            ),

            "order": context.get(
                "order",
                {}
            ),

            "policy": context.get(
                "policy",
                []
            ),

            "previous_learning": context.get(
                "previous_learning",
                []
            ),

            "global_statistics": context.get(
                "global_statistics",
                {}
            ),

            "recommendation": context.get(
                "recommendation",
                {}
            ),

            "query": state.get(
                "query",
                ""
            ),

            "intent": state.get(
                "intent",
                "General Query"
            )

        }

        prompt = DECISION_PROMPT.format(

            context=json.dumps(
                prompt_context,
                indent=4
            )

        )

        try:

            result = llm.invoke(prompt)

            response = result.content.strip()

            # ------------------------------------------
            # Remove Markdown if returned
            # ------------------------------------------

            if response.startswith("```"):

                response = (
                    response
                    .replace("```json", "")
                    .replace("```", "")
                    .strip()
                )

            decision = json.loads(response)

            # ------------------------------------------
            # Decision
            # ------------------------------------------

            state["decision"] = decision.get(
                "decision",
                "resolve"
            ).lower()

            confidence = float(

                decision.get(
                    "confidence",
                    0.5
                )

            )

            state["confidence"] = confidence

            state["decision_confidence"] = confidence

            state["decision_reason"] = decision.get(

                "reason",

                "Decision generated from enterprise context."

            )

        except Exception as ex:

            print(f"DecisionAgent Error: {ex}")

            # ------------------------------------------
            # Safe fallback
            # ------------------------------------------

            recommendation = context.get(
                "recommendation",
                {}
            )

            recommended = str(

                recommendation.get(
                    "recommendation",
                    ""
                )

            ).lower()

            if "escalate" in recommended:

                state["decision"] = "escalate"

            else:

                state["decision"] = "resolve"

            state["confidence"] = 0.50

            state["decision_confidence"] = 0.50

            state["decision_reason"] = (
                "Fallback decision based on enterprise recommendation."
            )

        return state
