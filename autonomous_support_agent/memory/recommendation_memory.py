"""
==========================================================
Recommendation Memory

Stores AI improvement recommendations generated from
global learning trends.

These recommendations are later used by the Decision Agent
to improve future responses.

==========================================================
"""

from datetime import datetime

from config.settings import RECOMMENDATION_FILE

from utils.json_utils import load_json
from utils.json_utils import save_json

from utils.logger import log_info


class RecommendationMemory:

    def __init__(self):

        self.memory = load_json(
            RECOMMENDATION_FILE,
            {}
        )

    # -----------------------------------------------------
    # Save
    # -----------------------------------------------------

    def save(self):

        save_json(
            RECOMMENDATION_FILE,
            self.memory
        )

    # -----------------------------------------------------
    # Create / Upgrade Intent
    # -----------------------------------------------------

    def create_intent(
        self,
        intent: str
    ):

        defaults = {

            "recommendation": "",

            "confidence": 0.50,

            "generated_from_cases": 0,

            "positive_feedback": 0,

            "negative_feedback": 0,

            "examples": [],

            "history": [],

            "last_updated": ""

        }

        if intent not in self.memory:

            self.memory[intent] = defaults.copy()

        else:

            # Automatically upgrade older JSON files
            for key, value in defaults.items():

                self.memory[intent].setdefault(
                    key,
                    value
                )

        self.save()

    # -----------------------------------------------------
    # Update Recommendation
    # -----------------------------------------------------

    def update_recommendation(

        self,

        intent: str,

        recommendation: str,

        confidence: float = None,

        generated_from_cases: int = 1,

        example: dict = None,

        feedback_rating: str = None

    ):

        self.create_intent(intent)

        item = self.memory[intent]

        # ------------------------------------------
        # Backward compatibility
        # ------------------------------------------

        item.setdefault("positive_feedback", 0)
        item.setdefault("negative_feedback", 0)
        item.setdefault("history", [])
        item.setdefault("examples", [])
        item.setdefault("generated_from_cases", 0)
        item.setdefault("confidence", 0.50)
        item.setdefault("last_updated", "")

        # ------------------------------------------
        # Update Recommendation
        # ------------------------------------------

        item["recommendation"] = recommendation

        item["generated_from_cases"] += generated_from_cases

        # ------------------------------------------
        # Feedback Statistics
        # ------------------------------------------

        if feedback_rating:

            rating = feedback_rating.lower()

            if rating in [

                "positive",

                "yes",

                "good",

                "excellent",

                "thumbs_up",

                "👍"

            ]:

                item["positive_feedback"] += 1

            else:

                item["negative_feedback"] += 1

        total_feedback = (

            item["positive_feedback"]

            +

            item["negative_feedback"]

        )

        # ------------------------------------------
        # Confidence
        # ------------------------------------------

        if confidence is None:

            if total_feedback == 0:

                item["confidence"] = 0.50

            else:

                item["confidence"] = round(

                    item["positive_feedback"]

                    /

                    total_feedback,

                    2

                )

        else:

            item["confidence"] = confidence

        # ------------------------------------------
        # Timestamp
        # ------------------------------------------

        item["last_updated"] = datetime.now().isoformat()

        # ------------------------------------------
        # Example Cases
        # ------------------------------------------

        if example:

            item["examples"].append(example)

            # Keep last 20 examples
            item["examples"] = item["examples"][-20:]

        # ------------------------------------------
        # Recommendation History
        # ------------------------------------------

        item["history"].append({

            "timestamp": item["last_updated"],

            "recommendation": recommendation,

            "confidence": item["confidence"]

        })

        # Keep last 30 versions
        item["history"] = item["history"][-30:]

        self.save()

        log_info(

            f"Recommendation updated : {intent}"

        )

    # -----------------------------------------------------
    # Retrieve Recommendation
    # -----------------------------------------------------

    def get_recommendation(
        self,
        intent: str
    ):

        self.create_intent(intent)

        return self.memory[intent]

    # -----------------------------------------------------
    # Dashboard
    # -----------------------------------------------------

    def dashboard(self):

        return self.memory

    # -----------------------------------------------------
    # Top Recommendations
    # -----------------------------------------------------

    def top_recommendations(
        self,
        limit: int = 10
    ):

        recommendations = sorted(

            self.memory.items(),

            key=lambda item: item[1].get(
                "confidence",
                0
            ),

            reverse=True

        )

        return recommendations[:limit]

    # -----------------------------------------------------
    # Delete Recommendation
    # -----------------------------------------------------

    def clear_intent(
        self,
        intent: str
    ):

        if intent in self.memory:

            del self.memory[intent]

            self.save()
