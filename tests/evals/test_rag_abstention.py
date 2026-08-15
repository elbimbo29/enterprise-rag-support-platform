"""
============================================================
RAG Abstention Test

Purpose:
    Verify that the RAG pipeline refuses to generate an
    answer when no retrieved knowledge passes the
    relevance threshold.

Critical Safety Property:

    No relevant evidence
            ↓
        No LLM call
            ↓
        Safe response

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 3
============================================================
"""

import asyncio
from app.rag.guardrails import Guardrail
from app.rag.reranker import Reranker
from app.models.chat import ChatRequest
from app.rag.relevance_filter import RelevanceFilter
from app.services.rag_service import RAGService


class FakeRetriever:
    """
    Simulates retrieval of irrelevant knowledge.
    """

    async def retrieve_with_scores(
        self,
        query: str,
    ) -> list[dict]:

        return [
            {
                "chunk_id": 1,
                "content": (
                    "Enterprise Support Platform Refund Policy"
                ),
                "distance": 1.187875,
            },
            {
                "chunk_id": 2,
                "content": (
                    "International orders are eligible "
                    "for refunds."
                ),
                "distance": 1.391552,
            },
        ]


class FakeLLMService:
    """
    Fake LLM service used to verify that the LLM is
    NOT called during abstention.
    """

    def __init__(self) -> None:
        self.called = False

    async def generate_response(
        self,
        request,
        context=None,
    ):
        self.called = True

        raise AssertionError(
            "LLM should not be called when no relevant "
            "knowledge is available."
        )


async def main() -> None:

    retriever = FakeRetriever()

    relevance_filter = RelevanceFilter(
        threshold=0.90,
    )

    llm_service = FakeLLMService()

    reranker = Reranker()
    guardrail = Guardrail()

    rag_service = RAGService(
        retriever=retriever,
        reranker=reranker,
        relevance_filter=relevance_filter,
        llm_service=llm_service,
        guardrail=guardrail,
    )

    request = ChatRequest(
        message=(
            "What is the warranty period for the product?"
        )
    )

    response = await rag_service.generate_response(
        request
    )

    print("=" * 60)
    print("RAG ABSTENTION TEST")
    print("=" * 60)

    print()
    print("QUESTION:")
    print(request.message)

    print()
    print("RESPONSE:")
    print(response.message)

    print()
    print("LLM CALLED:")
    print(llm_service.called)

    assert llm_service.called is False

    assert (
        response.message
        == (
            "I don't have enough information in the "
            "available support documentation to answer "
            "that question."
        )
    )

    print()
    print("SUCCESS")
    print(
        "RAG correctly abstained without calling the LLM."
    )


if __name__ == "__main__":
    asyncio.run(main())