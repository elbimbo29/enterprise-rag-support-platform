"""
============================================================
RAG Ingestion Service

Purpose:
    Processes knowledge-base documents and stores their
    embeddings in the vector store.

Responsibilities:
    - Load documents.
    - Split documents into chunks.
    - Generate embeddings for chunks.
    - Store chunks and embeddings in the vector store.

Architecture Position:

    Document
        │
        ▼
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

Design Principle:
    Ingestion is separated from query-time retrieval.
    Documents are processed once and reused by the
    retrieval pipeline.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import logging
from pathlib import Path

from app.rag.chunker import chunk_text
from app.rag.document_loader import load_document
from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import VectorStore


logger = logging.getLogger(__name__)


class IngestionService:
    """
    Coordinates the document ingestion pipeline.
    """

    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_store: VectorStore,
        chunk_size: int = 200,
        chunk_overlap: int = 40,
    ) -> None:
        """
        Initialize the ingestion service.

        Args:
            embedding_service:
                Service used to generate embeddings.

            vector_store:
                Store used to persist document chunks and
                their embeddings.

            chunk_size:
                Maximum chunk size.

            chunk_overlap:
                Number of overlapping characters between
                chunks when splitting large content.
        """

        self.embedding_service = embedding_service
        self.vector_store = vector_store
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    async def ingest_document(
        self,
        file_path: str | Path,
    ) -> int:
        """
        Ingest a document into the vector store.

        Args:
            file_path:
                Path to the document being ingested.

        Returns:
            Number of chunks successfully ingested.
        """

        logger.info(
            "Starting document ingestion: %s",
            file_path,
        )

        # ----------------------------------------------------
        # Step 1: Load document
        # ----------------------------------------------------

        content = load_document(file_path)

        # ----------------------------------------------------
        # Step 2: Create chunks
        # ----------------------------------------------------

        chunks = chunk_text(
            content,
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
        )

        logger.info(
            "Document split into %d chunks.",
            len(chunks),
        )

        if not chunks:
            logger.warning(
                "Document contains no ingestible content: %s",
                file_path,
            )
            return 0

        # ----------------------------------------------------
        # Step 3: Generate embeddings
        # ----------------------------------------------------

        embeddings = []

        for chunk in chunks:
            embedding = (
                await self.embedding_service.create_embedding(
                    chunk
                )
            )

            embeddings.append(embedding)

        logger.info(
            "Generated %d embeddings.",
            len(embeddings),
        )

        # ----------------------------------------------------
        # Step 4: Store chunks and embeddings
        # ----------------------------------------------------

        self.vector_store.add_documents(
            chunks=chunks,
            embeddings=embeddings,
        )

        logger.info(
            "Document ingestion completed: %s",
            file_path,
        )

        return len(chunks)

# ============================================================
# Development Entry Point
# ============================================================

import asyncio


async def main() -> None:
    """
    Run the document ingestion pipeline.
    """

    embedding_service = EmbeddingService()

    vector_store = VectorStore()

    ingestion_service = IngestionService(
        embedding_service=embedding_service,
        vector_store=vector_store,
    )

    chunks_ingested = await ingestion_service.ingest_document(
        "data/documents/refund-policy.txt"
    )

    print(
        f"INGESTION COMPLETE\n"
        f"Chunks ingested: {chunks_ingested}"
    )


if __name__ == "__main__":
    asyncio.run(main())