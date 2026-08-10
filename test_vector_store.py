"""
============================================================
Vector Store Test

Purpose:
    Verify that document chunks can be embedded, stored,
    and retrieved using semantic similarity.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import asyncio

from app.rag.chunker import chunk_text
from app.rag.document_loader import load_document
from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import VectorStore


async def main() -> None:

    # ========================================================
    # Load Document
    # ========================================================

    content = load_document(
        "data/documents/refund-policy.txt"
    )

    # ========================================================
    # Create Chunks
    # ========================================================

    chunks = chunk_text(
        content,
        chunk_size=200,
        chunk_overlap=40,
    )

    print(f"\nCreated {len(chunks)} chunks.")

    # ========================================================
    # Create Embeddings
    # ========================================================

    embedding_service = EmbeddingService()

    embeddings = []

    for chunk in chunks:
        embedding = await embedding_service.create_embedding(
            chunk
        )

        embeddings.append(embedding)

    print(
        f"Created {len(embeddings)} embeddings."
    )

    # ========================================================
    # Store Embeddings
    # ========================================================

    vector_store = VectorStore()

    vector_store.add_documents(
        chunks=chunks,
        embeddings=embeddings,
    )

    print("Documents stored successfully.")

    # ========================================================
    # Create Query Embedding
    # ========================================================

    query = (
        "Can I get a refund for an international order?"
    )

    query_embedding = (
        await embedding_service.create_embedding(query)
    )

    # ========================================================
    # Semantic Search
    # ========================================================

    results = vector_store.search(
        query_embedding=query_embedding,
        top_k=2,
    )

    print("\nQUERY:")
    print(query)

    print("\nRETRIEVED CHUNKS:")

    for index, result in enumerate(results, start=1):
        print("\n" + "=" * 60)
        print(f"RESULT {index}")
        print("=" * 60)
        print(result)


if __name__ == "__main__":
    asyncio.run(main())