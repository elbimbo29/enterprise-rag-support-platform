"""
============================================================
RAG Guardrails

Purpose:
    Provides simple safety checks for generated responses.

Responsibilities:
    - Inspect LLM-generated responses.
    - Detect unsupported guarantees or dangerous claims.
    - Prevent unsafe responses from reaching the customer.
    - Return a safe fallback response when necessary.

Architecture Position:

    RAGService
        │
        ▼
    LLMService
        │
        ▼
    Generated Response
        │
        ▼
    Guardrail
        │
        ├── Safe ──────► Customer
        │
        └── Unsafe ────► Safe Fallback

Design Principle:
    Guardrails provide a final safety layer around
    AI-generated responses.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    Guardrails – Phase 1
============================================================
"""

import logging


logger = logging.getLogger(__name__)


class Guardrail:
    """
    Performs basic safety checks on LLM-generated responses.
    """

    def __init__(self) -> None:
        """
        Initialize the guardrail.
        """

        self.blocked_phrases = [
            "guaranteed refund",
            "guarantee your refund",
            "guaranteed approval",
            "guarantee approval",
            "refund is guaranteed",
        ]

    def validate(
        self,
        response: str,
    ) -> str:
        """
        Validate an LLM-generated response.

        Args:
            response:
                Generated response from the LLM.

        Returns:
            Original response if safe.

            Safe fallback response if the response
            contains a blocked phrase.
        """

        if not response.strip():
            logger.warning(
                "LLM returned an empty response."
            )

            return (
                "I'm sorry, but I wasn't able to generate "
                "a response. Please try again."
            )

        normalized_response = response.lower()

        for phrase in self.blocked_phrases:

            if phrase in normalized_response:

                logger.warning(
                    "Guardrail blocked generated response. "
                    "Detected phrase: %s",
                    phrase,
                )

                return (
                    "I can provide information based on the "
                    "available support documentation, but I "
                    "cannot guarantee an outcome."
                )

        logger.info(
            "Guardrail validation passed."
        )

        return response