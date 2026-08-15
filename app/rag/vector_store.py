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
    - Provide semantic search interfaces.
    - Preserve chunk metadata for evaluation and provenance.
    - Expose vector distance for retrieval analysis.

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
    The vector store is responsible for persistence,
    similarity search, and document metadata.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 1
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

        Chunk IDs are 1-based so they correspond directly
        with the chunk numbers used by the evaluation dataset.
        """

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Number of chunks must match number of embeddings."
            )

        if not chunks:
            return

        ids = [
            f"chunk-{index + 1}"
            for index in range(len(chunks))
        ]

        metadatas = [
            {
                "chunk_id": index + 1,
            }
            for index in range(len(chunks))
        ]

        self.collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas,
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

        This method preserves the existing interface used
        by the current RAG generation pipeline.
        """

        results = self.search_with_metadata(
            query_embedding=query_embedding,
            top_k=top_k,
        )

        return [
            result["content"]
            for result in results
        ]

    def search_with_metadata(
        self,
        query_embedding: list[float],
        top_k: int = 3,
    ) -> list[dict]:
        """
        Search for relevant chunks while preserving metadata
        and vector distance information.

        Returns:
            A list containing:

                - chunk_id
                - content
                - distance
        """

        if top_k <= 0:
            raise ValueError(
                "top_k must be greater than zero."
            )

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=[
                "documents",
                "metadatas",
                "distances",
            ],
        )

        documents = results.get(
            "documents",
            [[]],
        )[0]

        metadatas = results.get(
            "metadatas",
            [[]],
        )[0]

        distances = results.get(
            "distances",
            [[]],
        )[0]

        retrieved_results = []

        for document, metadata, distance in zip(
            documents,
            metadatas,
            distances,
        ):
            chunk_id = metadata.get(
                "chunk_id"
            )

            retrieved_results.append(
                {
                    "chunk_id": int(chunk_id),
                    "content": document,
                    "distance": distance,
                }
            )

        logger.info(
            "Vector search returned %d chunks.",
            len(retrieved_results),
        )

        return retrieved_results