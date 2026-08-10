
"""
============================================================
LLM Service

Purpose:
    Provides the application's integration layer for
    Large Language Model (LLM) providers.

Responsibilities:
    - Receive validated chat requests.
    - Accept retrieved RAG context.
    - Construct the prompt sent to the LLM.
    - Communicate with the configured LLM provider.
    - Process the LLM response.
    - Return a ChatResponse object.

Architecture Position:

    ChatRequest
        │
        ▼
    Chat Route
        │
        ├───────────────┐
        │               │
        ▼               ▼
    Retriever       LLMService
        │               │
        ▼               │
  Relevant Context      │
        │               │
        └───────┬───────┘
                ▼
          Prompt + Context
                │
                ▼
           LLM Provider
                │
                ▼
          ChatResponse

Design Principle:
    The service layer contains AI-specific logic while
    remaining independent from HTTP/FastAPI concerns.

    Retrieval and generation remain separate responsibilities:
        Retriever  → finds relevant knowledge
        LLMService → generates the answer

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import logging

from openai import APIError, AsyncOpenAI

from app.core.config import settings
from app.core.exceptions import LLMServiceError
from app.models.chat import ChatRequest, ChatResponse


logger = logging.getLogger(__name__)


class LLMService:
    """
    Handles communication between the application and
    the configured Large Language Model provider.
    """

    def __init__(self) -> None:
        """
        Initialize the LLM client using application settings.
        """

        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key,
        )

        self.model = settings.openai_model

    async def generate_response(
        self,
        request: ChatRequest,
        context: list[str] | None = None,
    ) -> ChatResponse:
        """
        Generate an AI response for the incoming chat request.

        Args:
            request:
                Validated ChatRequest containing the user's
                message.

            context:
                Optional list of relevant knowledge chunks
                retrieved from the RAG pipeline.

        Returns:
            ChatResponse containing the LLM-generated response.

        Raises:
            LLMServiceError:
                If the LLM provider or another unexpected
                error prevents response generation.
        """

        logger.info(
            "Sending request to LLM model: %s",
            self.model,
        )

        # ====================================================
        # Build System Prompt
        # ====================================================

        system_prompt = (
            "You are a helpful customer support assistant. "
            "Provide clear, accurate, and professional responses. "
            "When relevant knowledge is provided, use it as "
            "the primary source of truth. "
            "Do not invent company policies, rules, or facts "
            "that are not supported by the provided knowledge."
        )

        # ====================================================
        # Build User Message
        # ====================================================

        user_message = request.message

        if context:
            knowledge_context = "\n\n".join(context)

            user_message = (
                "Relevant knowledge:\n\n"
                f"{knowledge_context}\n\n"
                "Customer question:\n\n"
                f"{request.message}"
            )

            logger.info(
                "RAG context included in LLM request: %d chunks",
                len(context),
            )

        else:
            logger.info(
                "No RAG context provided."
            )

        # ====================================================
        # Call LLM Provider
        # ====================================================

        try:

            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {
                        "role": "user",
                        "content": user_message,
                    },
                ],
            )

        except APIError as exc:

            logger.exception(
                "LLM provider returned an API error"
            )

            raise LLMServiceError() from exc

        except Exception as exc:

            logger.exception(
                "Unexpected error occurred while calling the LLM"
            )

            raise LLMServiceError() from exc

        # ====================================================
        # Process Response
        # ====================================================

        logger.info(
            "LLM response received successfully"
        )

        message = response.choices[0].message.content

        return ChatResponse(
            message=message or "",
        )