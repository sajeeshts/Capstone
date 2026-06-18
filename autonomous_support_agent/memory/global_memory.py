"""
==========================================================
Global Learning Memory

Stores learning across ALL customers.

Purpose
-------
Identify trends from collective customer interactions.

Example:

Damaged Product

    Total Cases = 45

    Escalate = 39

    Resolve = 6

Recommendation:

Always escalate.

==========================================================
"""

from config import GLOBAL_LEARNING_FILE

from utils.json_utils import load_json
from utils.json_utils import save_json
from utils.logger import log_info


class GlobalMemory:

    def __init__(self):

        self.memory = load_json(
            GLOBAL_LEARNING_FILE,
            {}
        )

    # -----------------------------------------------------
    # Save
    # -----------------------------------------------------

    def save(self):

        save_json(
            GLOBAL_LEARNING_FILE,
            self.memory)

    # -----------------------------------------------------
    # Initialize Intent
    # -----------------------------------------------------

    def create_intent(
        self,
        intent: str
    ):

        if intent in self.memory:
            return

        self.memory[intent] = {

            "total_cases": 0,

            "resolved": 0,

            "escalated": 0,

            "positive_feedback": 0,

            "negative_feedback": 0,

            "common_feedback": [],

            "recommendation": ""

        }

        self.save()

    # -----------------------------------------------------
    # Update Learning
    # -----------------------------------------------------

    def update_learning(

        self,

        intent: str,

        decision: str,

        feedback_rating: str,

        feedback: str

    ):

        self.create_intent(intent)

        stats = self.memory[intent]

        stats["total_cases"] += 1

        if decision.lower() == "resolve":

            stats["resolved"] += 1

        else:

            stats["escalated"] += 1

        if feedback_rating.lower() == "yes":

            stats["positive_feedback"] += 1

        else:

            stats["negative_feedback"] += 1

            stats["common_feedback"].append(
                feedback
            )

        self.save()

        log_info(
            f"Updated Global Learning : {intent}"
        )

    # -----------------------------------------------------
    # Recommendation
    # -----------------------------------------------------

    def generate_recommendation(
        self,
        intent: str
    ):

        self.create_intent(intent)

        stats = self.memory[intent]

        total = stats["total_cases"]

        if total == 0:

            return ""

        escalation_rate = (

            stats["escalated"] / total

        )

        if escalation_rate >= 0.70:

            recommendation = (

                "Recommend automatic escalation."

            )

        elif escalation_rate <= 0.30:

            recommendation = (

                "Recommend automatic resolution."

            )

        else:

            recommendation = (

                "LLM decision recommended."

            )

        stats["recommendation"] = recommendation

        self.save()

        return recommendation

    # -----------------------------------------------------
    # Get Intent Statistics
    # -----------------------------------------------------

    def get_statistics(
        self,
        intent: str
    ):

        self.create_intent(intent)

        return self.memory[intent]

    # -----------------------------------------------------
    # Dashboard Summary
    # -----------------------------------------------------

    def dashboard(self):

        return self.memory
