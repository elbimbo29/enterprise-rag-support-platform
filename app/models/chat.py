"""
============================================================
Chat Request & Response Models

Purpose:
    Defines the data contracts used by the chat API.

Responsibilities:
    - Validate incoming chat requests.
    - Define the structure of chat responses.
    - Provide type-safe data models for the API layer.

Architecture Position:

    Frontend
        │
        │ JSON
        ▼
    FastAPI
        │
        │ Pydantic validation
        ▼
    ChatRequest
        │
        ▼
    Route Handler
        │
        ▼
    AI Service
        │
        ▼
    ChatResponse
        │
        ▼
    FastAPI
        │
        │ JSON
        ▼
    Frontend

Used By:
    - Chat API route
    - AI Service
    - FastAPI request/response validation

Engineering Principle:
    API contracts should be explicit, validated, and
    independent from business logic.

Sprint:
    Sprint 2 – GPT-Powered Support Assistant
============================================================
"""

from pydantic import BaseModel


# ============================================================
# Chat Request
# ============================================================

class ChatRequest(BaseModel):
    """
    Represents an incoming chat request from the client.

    The frontend sends JSON such as:

        {
            "message": "How do I reset my password?"
        }

    FastAPI uses Pydantic to validate this JSON and
    convert it into a ChatRequest object.
    """

    message: str


# ============================================================
# Chat Response
# ============================================================

class ChatResponse(BaseModel):
    """
    Represents the response returned by the chat API.

    The AI Service will eventually create this object,
    and FastAPI will serialize it into JSON for the client.
    """

    message: str


# ============================================================
# Key Takeaways
# ============================================================
#
# ✓ ChatRequest defines the incoming API contract.
# ✓ ChatResponse defines the outgoing API contract.
# ✓ Pydantic validates the data.
# ✓ These models do not handle HTTP requests.
# ✓ These models do not call the LLM.
# ✓ Routes handle HTTP coordination.
# ✓ The AI Service handles LLM communication.
#
# ============================================================