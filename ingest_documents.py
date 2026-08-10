"""
============================================================
Document Ingestion Script

Purpose:
    Run the RAG ingestion pipeline independently from the
    application's query-time request flow.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import asyncio

from app.rag.embeddings import EmbeddingService
from app.rag.ingestion import IngestionService
from app.rag.vector_store import VectorStore


async def main() -> None:

    embedding_service = EmbeddingService()

    vector_store = VectorStore()

    ingestion_service = IngestionService(
        embedding_service=embedding_service,
        vector_store=vector_store,
    )

    chunks_ingested = (
        await ingestion_service.ingest_document(
            "data/documents/refund-policy.txt"
        )
    )

    print("\nINGESTION COMPLETE")
    print(f"Chunks ingested: {chunks_ingested}")


if __name__ == "__main__":
    asyncio.run(main())