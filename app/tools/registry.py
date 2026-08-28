"""
============================================================
Tool Registry

Purpose:
    Central registry for all tools available to Agents.

Responsibilities:
    - Store tool implementations.
    - Store LLM tool definitions.
    - Resolve a tool by name.
    - Execute the requested tool.

Architecture Position:

    Agent
      │
      ▼
    Tool Registry
      │
      ├── lookup_order
      ├── track_order
      └── request_refund
      │
      ▼
    Python Tool

Sprint:
    Sprint 4 – Agent and Tool Calling
============================================================
"""

import json
from typing import Any, Callable

from chromadb import logger

from app.tools.order_tools import lookup_order
from app.tools.refund_tool import request_refund
from app.tools.tracking_tool import track_order


# ============================================================
# Tool Implementations
# ============================================================

TOOL_FUNCTIONS: dict[str, Callable[..., Any]] = {
    "lookup_order": lookup_order,
    "track_order": track_order,
    "request_refund": request_refund,
}


# ============================================================
# LLM Tool Definitions
# ============================================================

TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "lookup_order",
            "description": (
                "Retrieve basic order information "
                "including status and estimated delivery."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": (
                            "The customer's order ID."
                        ),
                    },
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "track_order",
            "description": (
                "Retrieve shipment tracking information "
                "including carrier, tracking number, "
                "current location, and estimated delivery."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": (
                            "The customer's order ID."
                        ),
                    },
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "request_refund",
            "description": (
                "Submit a refund request for a customer "
                "order using the provided order ID and reason."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": (
                            "The customer's order ID."
                        ),
                    },
                    "reason": {
                        "type": "string",
                        "description": (
                            "The reason the customer "
                            "wants a refund."
                        ),
                    },
                },
                "required": [
                    "order_id",
                    "reason",
                ],
            },
        },
    },
]


# ============================================================
# Tool Execution
# ============================================================

def execute_tool(
    tool_name: str,
    arguments: dict,
) -> dict:

    if tool_name not in TOOL_FUNCTIONS:
        return {
            "success": False,
            "error": "unknown_tool",
            "message": (
                f"Tool '{tool_name}' is not registered."
            ),
        }

    tool_function = TOOL_FUNCTIONS[tool_name]

    try:
        result = tool_function(**arguments)

        return result

    except Exception as exc:
        logger.exception(
            "Tool execution failed: %s",
            tool_name,
        )

        return {
            "success": False,
            "error": "tool_execution_failed",
            "message": (
                f"Tool '{tool_name}' failed during execution."
            ),
        }