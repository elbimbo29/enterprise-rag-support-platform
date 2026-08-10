"""
============================================================
Embedding Service Test

Purpose:
    Verify that text can be converted into an embedding
    vector successfully.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import asyncio

from app.rag.embeddings import EmbeddingService


async def main() -> None:
    service = EmbeddingService()

    text = (
        "International orders are eligible for refunds "
        "within the same 30-day period."
    )

    embedding = await service.create_embedding(text)

    print("\nEMBEDDING CREATED SUCCESSFULLY")
    print(f"Vector dimensions: {len(embedding)}")
    print(f"First 5 values: {embedding[:5]}")


if __name__ == "__main__":
    asyncio.run(main())