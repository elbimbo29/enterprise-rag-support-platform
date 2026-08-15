"""
============================================================
Retriever Score Test

Purpose:
    Inspect Chroma vector distances for relevant and
    irrelevant queries.

This test helps us understand retrieval relevance before
introducing a similarity/relevance threshold.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 1
============================================================
"""

import asyncio

from app.rag.embeddings import EmbeddingService
from app.rag.retriever import Retriever
from app.rag.vector_store import VectorStore


async def run_query(
    retriever: Retriever,
    query: str,
) -> None:

    print()
    print("=" * 60)
    print(f"QUERY: {query}")
    print("=" * 60)

    results = await retriever.retrieve_with_metadata(
        query=query,
    )

    for index, result in enumerate(
        results,
        start=1,
    ):
        print()
        print(f"RESULT {index}")
        print(f"CHUNK ID: {result['chunk_id']}")
        print(
            f"DISTANCE: {result['distance']:.6f}"
        )
        print("CONTENT:")
        print(result["content"])


async def main() -> None:

    embedding_service = EmbeddingService()

    vector_store = VectorStore()

    retriever = Retriever(
        embedding_service=embedding_service,
        vector_store=vector_store,
        top_k=3,
    )

    # --------------------------------------------------------
    # Relevant query
    # --------------------------------------------------------

    await run_query(
        retriever,
        "Can I get a refund for an international order?",
    )

    # --------------------------------------------------------
    # Unknown / out-of-domain query
    # --------------------------------------------------------

    await run_query(
        retriever,
        "What is the warranty period for the product?",
    )


if __name__ == "__main__":
    asyncio.run(main())