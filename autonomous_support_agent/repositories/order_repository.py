"""
==========================================================
Order Repository

Handles all order data access.

Current Source:
    orders.json

Future:
    Database
    ERP
    SAP
    REST API

==========================================================
"""

from config.settings import ORDERS_FILE

from utils.json_utils import load_json


class OrderRepository:

    def __init__(self):

        self.orders = load_json(
            ORDERS_FILE,
            {}
        )

    # ---------------------------------------------
    # Get Order
    # ---------------------------------------------

    def get_order(
        self,
        order_id: str
    ):

        return self.orders.get(order_id)

    # ---------------------------------------------
    # Order Exists
    # ---------------------------------------------

    def exists(
        self,
        order_id: str
    ):

        return order_id in self.orders

    # ---------------------------------------------
    # Customer Orders
    # ---------------------------------------------

    def get_customer_orders(
        self,
        customer_id: str
    ):

        results = []

        for order in self.orders.values():

            if order["customer_id"] == customer_id:

                results.append(order)

        return results
