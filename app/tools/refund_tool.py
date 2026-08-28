"""
============================================================
Refund Tool

Purpose:
    Provides refund request functionality for customer orders.

Responsibilities:
    - Accept an order ID.
    - Accept a refund reason.
    - Create a refund request.
    - Return the refund request information.

Architecture Position:

    Agent
      │
      ▼
    LLM
      │
      ▼
    request_refund()
      │
      ▼
    Refund Result

Sprint:
    Sprint 4 – Agent and Tool Calling
============================================================
"""


def request_refund(
    order_id: str,
    reason: str,
) -> dict:

    orders = {
        "12345": True,
    }

    if order_id not in orders:
        return {
            "success": False,
            "error": "order_not_found",
            "message": (
                f"Order {order_id} could not be found."
            ),
        }

    return {
        "success": True,
        "refund": {
            "order_id": order_id,
            "refund_status": "refund_requested",
            "reason": reason,
            "message": (
                "Refund request has been submitted "
                "for review."
            ),
        },
    }