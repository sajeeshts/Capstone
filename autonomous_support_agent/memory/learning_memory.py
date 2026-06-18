"""
==========================================================
Learning Memory

Stores customer-specific learning.

Hierarchy

Customer
    └── Order
            └── Previous Cases

Used by:
    - Learning Agent
    - Decision Agent
    - Recommendation Engine

==========================================================
"""

from datetime import datetime

from config import LEARNING_MEMORY_FILE

from utils.json_utils import load_json
from utils.json_utils import save_json
from utils.logger import log_info


class LearningMemory:

    def __init__(self):

        self.memory = load_json(
            LEARNING_MEMORY_FILE,
            {}
        )

    # -----------------------------------------------------
    # Save
    # -----------------------------------------------------

    def save(self):

        save_json(
            LEARNING_MEMORY_FILE,
            self.memory
        )

    # -----------------------------------------------------
    # Create Customer
    # -----------------------------------------------------

    def create_customer(
        self,
        customer_id: str
    ):

        if customer_id not in self.memory:

            self.memory[customer_id] = {}

            self.save()

    # -----------------------------------------------------
    # Create Order
    # -----------------------------------------------------

    def create_order(

        self,

        customer_id: str,

        order_id: str

    ):

        self.create_customer(
            customer_id
        )

        if order_id not in self.memory[customer_id]:

            self.memory[customer_id][order_id] = []

            self.save()

    # -----------------------------------------------------
    # Store Learning
    # -----------------------------------------------------

    def add_learning(

        self,

        customer_id: str,

        order_id: str,

        query: str,

        ai_decision: str,

        correct_decision: str,

        feedback_rating: str,

        feedback: str,

        learning_reason: str,

        final_resolution: str

    ):

        self.create_order(
            customer_id,
            order_id
        )

        record = {

            "timestamp":
            datetime.now().isoformat(),

            "query":
            query,

            "ai_decision":
            ai_decision,

            "correct_decision":
            correct_decision,

            "feedback_rating":
            feedback_rating,

            "feedback":
            feedback,

            "learning_reason":
            learning_reason,

            "final_resolution":
            final_resolution

        }

        self.memory[
            customer_id
        ][
            order_id
        ].append(
            record
        )

        self.save()

        log_info(
            f"Learning stored for "
            f"{customer_id} / {order_id}"
        )

    # -----------------------------------------------------
    # Retrieve Customer Learning
    # -----------------------------------------------------

    def get_learning(

        self,

        customer_id: str,

        order_id: str

    ):

        self.create_order(
            customer_id,
            order_id
        )

        return self.memory[
            customer_id
        ][
            order_id
        ]

    # -----------------------------------------------------
    # Find Similar Query
    # -----------------------------------------------------

    def find_similar_learning(

        self,

        customer_id: str,

        query: str

    ):

        if customer_id not in self.memory:

            return None

        query_words = set(
            query.lower().split()
        )

        best_match = None

        best_score = 0

        for order_cases in self.memory[
            customer_id
        ].values():

            for case in order_cases:

                stored_words = set(
                    case["query"].lower().split()
                )

                score = len(
                    query_words &
                    stored_words
                )

                if score > best_score:

                    best_score = score

                    best_match = case

        if best_score >= 2:

            return best_match

        return None

    # -----------------------------------------------------
    # Number of Learned Cases
    # -----------------------------------------------------

    def learning_count(

        self,

        customer_id: str

    ):

        if customer_id not in self.memory:

            return 0

        count = 0

        for order_cases in self.memory[
            customer_id
        ].values():

            count += len(order_cases)

        return count
