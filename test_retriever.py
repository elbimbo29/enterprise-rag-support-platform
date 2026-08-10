"""
============================================================
Retriever Test

Purpose:
    Verify that the Retriever can convert a user question
    into an embedding and retrieve relevant knowledge-base
    chunks.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import asyncio

from app.rag.chunker import chunk_text
from app.rag.document_loader import load_document
from app.rag.embeddings import EmbeddingService
from app.rag.retriever import Retriever
from app.rag.vector_store import VectorStore


async def main() -> None:

    # ========================================================
    # Load Knowledge Base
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

    # ========================================================
    # Store Knowledge
    # ========================================================

    vector_store = VectorStore()

    vector_store.add_documents(
        chunks=chunks,
        embeddings=embeddings,
    )

    # ========================================================
    # Create Retriever
    # ========================================================

    retriever = Retriever(
        embedding_service=embedding_service,
        vector_store=vector_store,
        top_k=2,
    )

    # ========================================================
    # Retrieve Knowledge
    # ========================================================

    query = (
        "Can I get a refund for an international order?"
    )

    results = await retriever.retrieve(query)

    # ========================================================
    # Display Results
    # ========================================================

    print("\nQUERY:")
    print(query)

    print("\nRETRIEVED KNOWLEDGE:")

    for index, result in enumerate(results, start=1):
        print("\n" + "=" * 60)
        print(f"RESULT {index}")
        print("=" * 60)
        print(result)


if __name__ == "__main__":
    asyncio.run(main())