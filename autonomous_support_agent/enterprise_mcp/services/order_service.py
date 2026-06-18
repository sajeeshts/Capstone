"""
==========================================================
Order Service

Enterprise Order Service

Used through MCP.

==========================================================
"""

from repositories.order_repository import OrderRepository

from ..models import MCPResponse


class OrderService:

    def __init__(self):

        self.repository = OrderRepository()

    # -----------------------------------------------------
    # Direct methods used by FastMCP tools
    # -----------------------------------------------------

    def get_order(self, order_id: str):
        """
        Returns a single order.
        Used by server.py -> get_order() tool.
        """
        return self.repository.get_order(order_id)

    def get_customer_orders(self, customer_id: str):
        """
        Returns all orders for a customer.
        """
        return self.repository.get_customer_orders(customer_id)

    # -----------------------------------------------------
    # Legacy MCP Request Handler
    # -----------------------------------------------------

    def handle(
        self,
        request
    ):

        if request.action == "get_order":

            order = self.get_order(

                request.payload["order_id"]

            )

            if order is None:

                return MCPResponse(

                    success=False,

                    data=None,

                    message="Order not found."

                )

            return MCPResponse(

                success=True,

                data=order

            )

        if request.action == "customer_orders":

            orders = self.get_customer_orders(

                request.payload["customer_id"]

            )

            return MCPResponse(

                success=True,

                data=orders

            )

        return MCPResponse(

            success=False,

            data=None,

            message="Unknown Order Action"

        )
