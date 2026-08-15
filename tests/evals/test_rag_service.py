"""
============================================================
RAG Service Test

Purpose:
    Verify that RAGService correctly orchestrates:

        Retriever
            ↓
        RelevanceFilter
            ↓
        LLMService

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 2
============================================================
"""

import asyncio
from app.rag.guardrails import Guardrail
from app.rag.reranker import Reranker
from app.models.chat import ChatRequest
from app.rag.embeddings import EmbeddingService
from app.rag.relevance_filter import RelevanceFilter
from app.rag.retriever import Retriever
from app.rag.vector_store import VectorStore
from app.services.llm_service import LLMService
from app.services.rag_service import RAGService


async def main() -> None:

    # --------------------------------------------------------
    # Initialize dependencies
    # --------------------------------------------------------

    embedding_service = EmbeddingService()

    vector_store = VectorStore()

    retriever = Retriever(
        embedding_service=embedding_service,
        vector_store=vector_store,
        top_k=3,
    )

    relevance_filter = RelevanceFilter(
        threshold=0.90,
    )

    llm_service = LLMService()

    reranker = Reranker()
    guardrail = Guardrail()

    rag_service = RAGService(
        retriever=retriever,
        reranker=reranker,
        relevance_filter=relevance_filter,
        llm_service=llm_service,
        guardrail=guardrail,
    )

    # --------------------------------------------------------
    # Test question
    # --------------------------------------------------------

    request = ChatRequest(
        message=(
            "Can I get a refund for an international order?"
        )
    )

    # --------------------------------------------------------
    # Execute RAG pipeline
    # --------------------------------------------------------

    response = await rag_service.generate_response(
        request
    )

    print("=" * 60)
    print("RAG SERVICE TEST")
    print("=" * 60)

    print()
    print("QUESTION:")
    print(request.message)

    print()
    print("ANSWER:")
    print(response.message)

    print()
    print("SUCCESS")
    print("RAGService completed the full pipeline.")


if __name__ == "__main__":
    asyncio.run(main())