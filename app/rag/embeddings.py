"""
============================================================
Embedding Service

Purpose:
    Converts text into numerical vector representations
    that can be used for semantic search.

Responsibilities:
    - Communicate with the configured embedding provider.
    - Convert text into embedding vectors.
    - Keep embedding-specific logic separate from LLM
      response generation.

Architecture Position:

    Text Chunks
         │
         ▼
    Embedding Service
         │
         ▼
    Embedding Vectors
         │
         ▼
    Vector Store

Design Principle:
    Embedding generation is separate from LLM generation.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import logging

from openai import AsyncOpenAI

from app.core.config import settings


logger = logging.getLogger(__name__)


class EmbeddingService:
    """
    Handles generation of embedding vectors for text.
    """

    def __init__(self) -> None:
        """
        Initialize the embedding client.
        """

        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key,
        )

        self.model = settings.openai_embedding_model

    async def create_embedding(
        self,
        text: str,
    ) -> list[float]:
        """
        Generate an embedding vector for a piece of text.

        Args:
            text:
                Text to convert into an embedding.

        Returns:
            A numerical embedding vector.
        """

        logger.info(
            "Creating embedding using model: %s",
            self.model,
        )

        response = await self.client.embeddings.create(
            model=self.model,
            input=text,
        )

        embedding = response.data[0].embedding

        logger.info(
            "Embedding created successfully. Dimensions: %d",
            len(embedding),
        )

        return embedding