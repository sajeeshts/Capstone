"""
==========================================================
Customer Memory

Stores long-term memory for each customer.

Purpose
-------
Remember customer-specific preferences and interaction
history to personalize future responses.

Keyed by Customer ID.

==========================================================
"""

from config.settings import CUSTOMER_MEMORY_FILE

from utils.json_utils import load_json
from utils.json_utils import save_json

from utils.logger import log_info


class CustomerMemory:
    """
    Customer Memory Manager
    """

    def __init__(self):

        self.memory = load_json(
            CUSTOMER_MEMORY_FILE,
            {}
        )

    # -----------------------------------------------------
    # Save
    # -----------------------------------------------------

    def save(self):

        save_json(
            CUSTOMER_MEMORY_FILE,
            self.memory
        )

    # -----------------------------------------------------
    # Create Customer
    # -----------------------------------------------------

    def create_customer(
        self,
        customer_id: str
    ):

        if customer_id in self.memory:
            return

        self.memory[customer_id] = {

            "complaint_count": 0,

            "interaction_count": 0,

            "preferred_resolution": "",

            "preferred_response_style": "standard",

            "last_feedback": "",

            "last_feedback_rating": "",

            "last_order": "",

            "customer_satisfaction": 0.0,

            # ------------------------------------------
            # AI Learning Fields
            # ------------------------------------------

            "last_intent": "",

            "feedback_history": []

        }

        self.save()

        log_info(
            f"Customer created : {customer_id}"
        )

    # -----------------------------------------------------
    # Get Customer
    # -----------------------------------------------------

    def get_customer(
        self,
        customer_id: str
    ):

        self.create_customer(
            customer_id
        )

        return self.memory[
            customer_id
        ]

    # -----------------------------------------------------
    # Complaint Count
    # -----------------------------------------------------

    def increment_complaints(
        self,
        customer_id: str
    ):

        self.create_customer(
            customer_id
        )

        self.memory[
            customer_id
        ][
            "complaint_count"
        ] += 1

        self.save()

    # -----------------------------------------------------
    # Interaction Count
    # -----------------------------------------------------

    def increment_interactions(
        self,
        customer_id: str
    ):

        self.create_customer(
            customer_id
        )

        self.memory[
            customer_id
        ][
            "interaction_count"
        ] += 1

        self.save()

    # -----------------------------------------------------
    # Preferred Resolution
    # -----------------------------------------------------

    def update_preferred_resolution(
        self,
        customer_id: str,
        resolution: str
    ):

        self.create_customer(
            customer_id
        )

        self.memory[
            customer_id
        ][
            "preferred_resolution"
        ] = resolution

        self.save()

    # -----------------------------------------------------
    # Response Style
    # -----------------------------------------------------

    def update_response_style(
        self,
        customer_id: str,
        style: str
    ):

        self.create_customer(
            customer_id
        )

        self.memory[
            customer_id
        ][
            "preferred_response_style"
        ] = style

        self.save()

    # -----------------------------------------------------
    # Update Feedback
    # -----------------------------------------------------

    def update_feedback(
        self,
        customer_id: str,
        rating: str,
        feedback: str,
        intent: str = ""
    ):

        self.create_customer(
            customer_id
        )

        customer = self.memory[
            customer_id
        ]

        customer[
            "last_feedback_rating"
        ] = rating

        customer[
            "last_feedback"
        ] = feedback

        customer[
            "last_intent"
        ] = intent

        customer.setdefault(
            "feedback_history",
            []
        )

        customer[
            "feedback_history"
        ].append(
            {
                "intent": intent,
                "rating": rating,
                "feedback": feedback
            }
        )

        self.save()

    # -----------------------------------------------------
    # Save Feedback
    # -----------------------------------------------------

    def save_feedback(
        self,
        customer_id: str,
        intent: str,
        rating: str,
        comment: str
    ):

        self.update_feedback(
            customer_id,
            rating,
            comment,
            intent
        )

    # -----------------------------------------------------
    # Feedback History
    # -----------------------------------------------------

    def get_feedback_history(
        self,
        customer_id: str
    ):

        self.create_customer(
            customer_id
        )

        return self.memory[
            customer_id
        ].get(
            "feedback_history",
            []
        )

    # -----------------------------------------------------
    # Satisfaction
    # -----------------------------------------------------

    def update_satisfaction(
        self,
        customer_id: str,
        score: float
    ):

        self.create_customer(
            customer_id
        )

        self.memory[
            customer_id
        ][
            "customer_satisfaction"
        ] = score

        self.save()

    # -----------------------------------------------------
    # Last Order
    # -----------------------------------------------------

    def update_last_order(
        self,
        customer_id: str,
        order_id: str
    ):

        self.create_customer(
            customer_id
        )

        self.memory[
            customer_id
        ][
            "last_order"
        ] = order_id

        self.save()
