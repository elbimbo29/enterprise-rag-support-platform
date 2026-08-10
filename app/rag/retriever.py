"""
============================================================
Retriever

Purpose:
    Finds the most relevant document chunks for a user's
    question using semantic similarity.

Responsibilities:
    - Convert the user's question into an embedding.
    - Search the vector store.
    - Return the most relevant document chunks.

Architecture Position:

    User Question
         │
         ▼
      Retriever
         │
         ├── Embedding Service
         │       │
         │       ▼
         │    Query Vector
         │
         └── Vector Store
                 │
                 ▼
          Relevant Chunks

Design Principle:
    The retriever coordinates embedding generation and
    vector search. It does not generate the final answer.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import logging

from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import VectorStore


logger = logging.getLogger(__name__)


class Retriever:
    """
    Retrieves relevant knowledge-base chunks for a query.
    """

    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_store: VectorStore,
        top_k: int = 3,
    ) -> None:
        """
        Initialize the retriever.

        Args:
            embedding_service:
                Service used to convert the query into a vector.

            vector_store:
                Store used to perform semantic similarity search.

            top_k:
                Number of relevant chunks to retrieve.
        """

        if top_k <= 0:
            raise ValueError(
                "top_k must be greater than zero."
            )

        self.embedding_service = embedding_service
        self.vector_store = vector_store
        self.top_k = top_k

    async def retrieve(
        self,
        query: str,
    ) -> list[str]:
        """
        Retrieve the most relevant chunks for a query.

        Args:
            query:
                User's natural-language question.

        Returns:
            A list of relevant document chunks.
        """

        if not query.strip():
            raise ValueError(
                "Query cannot be empty."
            )

        logger.info(
            "Retrieving relevant chunks for query."
        )

        # ----------------------------------------------------
        # Step 1: Convert the question into an embedding
        # ----------------------------------------------------

        query_embedding = (
            await self.embedding_service.create_embedding(
                query
            )
        )

        # ----------------------------------------------------
        # Step 2: Search the vector store
        # ----------------------------------------------------

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=self.top_k,
        )

        logger.info(
            "Retrieved %d relevant chunks.",
            len(results),
        )

        return results