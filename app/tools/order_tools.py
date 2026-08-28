"""
============================================================
Order Tools

Purpose:
    Provides tools that an Agent can use to retrieve
    customer order information.

Sprint:
    Sprint 4 – Agent & Tool Calling
============================================================
"""

import logging


logger = logging.getLogger(__name__)


# Temporary in-memory order data.
# Later this can be replaced by a real database or API.
ORDERS = {
    "12345": {
        "order_id": "12345",
        "status": "shipped",
        "estimated_delivery": "August 20",
    },
    "67890": {
        "order_id": "67890",
        "status": "processing",
        "estimated_delivery": "August 23",
    },
}


def lookup_order(order_id: str) -> dict:
    """
    Look up basic order information.
    """

    orders = {
        "12345": {
            "order_id": "12345",
            "status": "shipped",
            "estimated_delivery": "August 20",
        }
    }

    order = orders.get(order_id)

    if order is None:
        return {
            "success": False,
            "error": "order_not_found",
            "message": (
                f"Order {order_id} could not be found."
            ),
        }

    return {
        "success": True,
        "order": order,
    }