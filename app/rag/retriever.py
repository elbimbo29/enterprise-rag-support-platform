"""
============================================================
Retriever

Purpose:
    Finds the most relevant document chunks for a user's
    question using semantic similarity.

Responsibilities:
    - Convert the user's question into an embedding.
    - Search the vector store.
    - Return relevant document chunks.
    - Preserve chunk metadata for evaluation and provenance.
    - Preserve vector similarity distances for relevance filtering.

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
                 +
              Metadata
                 +
              Distance

Design Principle:
    The retriever coordinates embedding generation and
    vector search.

    It does not:
        - generate answers
        - apply LLM logic
        - decide the final response

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 1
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
                Service used to convert the query into
                an embedding vector.

            vector_store:
                Store used to perform semantic similarity
                search.

            top_k:
                Maximum number of chunks to retrieve.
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
        Retrieve relevant document chunks.

        This preserves the original interface used by
        the existing RAG generation pipeline.

        Args:
            query:
                User's natural-language question.

        Returns:
            A list of relevant document chunks.
        """

        results = await self.retrieve_with_metadata(
            query=query,
        )

        return [
            result["content"]
            for result in results
        ]

    async def retrieve_with_metadata(
        self,
        query: str,
    ) -> list[dict]:
        """
        Retrieve relevant chunks while preserving metadata.

        Returns:
            A list of dictionaries containing:

            {
                "chunk_id": int,
                "content": str
            }
        """

        if not query.strip():
            raise ValueError(
                "Query cannot be empty."
            )

        logger.info(
            "Retrieving relevant chunks for query."
        )

        # ----------------------------------------------------
        # Step 1: Convert question into embedding
        # ----------------------------------------------------

        query_embedding = (
            await self.embedding_service.create_embedding(
                query
            )
        )

        # ----------------------------------------------------
        # Step 2: Search vector store
        # ----------------------------------------------------

        results = self.vector_store.search_with_metadata(
            query_embedding=query_embedding,
            top_k=self.top_k,
        )

        logger.info(
            "Retrieved %d relevant chunks.",
            len(results),
        )

        return results

    async def retrieve_with_scores(
        self,
        query: str,
    ) -> list[dict]:
        """
        Retrieve relevant chunks together with their
        chunk IDs, content, and vector distances.

        This method is used by the relevance filtering
        stage of the RAG pipeline.

        Returns:
            A list of dictionaries containing:

            {
                "chunk_id": int,
                "content": str,
                "distance": float
            }
        """

        if not query.strip():
            raise ValueError(
                "Query cannot be empty."
            )

        logger.info(
            "Retrieving chunks with metadata and scores."
        )

        # ----------------------------------------------------
        # Step 1: Convert question into embedding
        # ----------------------------------------------------

        query_embedding = (
            await self.embedding_service.create_embedding(
                query
            )
        )

        # ----------------------------------------------------
        # Step 2: Search vector store with distances
        # ----------------------------------------------------

        results = self.vector_store.search_with_metadata(
            query_embedding=query_embedding,
            top_k=self.top_k,
        )

        logger.info(
            "Retrieved %d chunks with metadata and scores.",
            len(results),
        )

        return results