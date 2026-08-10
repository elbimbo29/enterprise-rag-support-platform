"""
============================================================
Vector Store

Purpose:
    Stores document chunks and their embedding vectors so
    they can later be searched using semantic similarity.

Responsibilities:
    - Initialize the local Chroma vector database.
    - Create or retrieve the document collection.
    - Store document chunks and embeddings.
    - Provide a semantic search interface.

Architecture Position:

    Document Loader
          │
          ▼
       Chunker
          │
          ▼
      Embeddings
          │
          ▼
     Vector Store
          │
          ▼
      Retriever

Design Principle:
    The vector store is responsible for persistence and
    similarity search. It should not contain LLM logic.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import logging

import chromadb


logger = logging.getLogger(__name__)


class VectorStore:
    """
    Handles storage and retrieval of document embeddings.
    """

    def __init__(
        self,
        persist_directory: str = "./data/vector_store",
        collection_name: str = "support_documents",
    ) -> None:
        """
        Initialize the local Chroma vector store.

        Args:
            persist_directory:
                Directory where Chroma stores its data.

            collection_name:
                Name of the collection containing our
                document chunks.
        """

        self.client = chromadb.PersistentClient(
            path=persist_directory,
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
        )

        logger.info(
            "Vector store initialized: %s",
            collection_name,
        )

    def add_documents(
        self,
        chunks: list[str],
        embeddings: list[list[float]],
    ) -> None:
        """
        Store document chunks and their embeddings.

        Args:
            chunks:
                Text chunks produced by the chunker.

            embeddings:
                Embedding vector corresponding to each chunk.
        """

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Number of chunks must match number of embeddings."
            )

        if not chunks:
            return

        ids = [
            f"chunk-{index}"
            for index in range(len(chunks))
        ]

        self.collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
        )

        logger.info(
            "Stored %d document chunks.",
            len(chunks),
        )

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 3,
    ) -> list[str]:
        """
        Search for the most semantically similar chunks.

        Args:
            query_embedding:
                Embedding vector representing the user's query.

            top_k:
                Maximum number of chunks to return.

        Returns:
            The most relevant document chunks.
        """

        if top_k <= 0:
            raise ValueError(
                "top_k must be greater than zero."
            )

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
        )

        documents = results.get("documents", [[]])[0]

        logger.info(
            "Vector search returned %d chunks.",
            len(documents),
        )

        return documents