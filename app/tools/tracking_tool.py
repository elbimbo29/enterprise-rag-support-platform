"""
============================================================
Tracking Tool

Purpose:
    Provides shipment tracking information for customer orders.

Responsibilities:
    - Accept an order ID.
    - Return tracking information.

Architecture Position:

    Agent
      │
      ▼
    LLM
      │
      ▼
    track_order()
      │
      ▼
    Tracking Result

Sprint:
    Sprint 4 – Agent and Tool Calling
============================================================
"""

def track_order(order_id: str) -> dict:

    orders = {
        "12345": {
            "order_id": "12345",
            "carrier": "DHL",
            "tracking_number": "DHL123456789",
            "status": "In transit",
            "last_location": "Singapore",
            "estimated_delivery": "August 20",
        }
    }

    order = orders.get(order_id)

    if order is None:
        return {
            "success": False,
            "error": "order_not_found",
            "message": (
                f"Tracking information for order "
                f"{order_id} could not be found."
            ),
        }

    return {
        "success": True,
        "tracking": order,
    }
