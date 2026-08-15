"""
============================================================
RAG Service

Purpose:
    Orchestrates the retrieval-augmented generation pipeline.

Responsibilities:
    - Receive a validated chat request.
    - Retrieve candidate knowledge.
    - Rerank retrieved candidates.
    - Filter candidates using the relevance threshold.
    - Abstain when no sufficiently relevant knowledge exists.
    - Pass accepted context to the LLM service.
    - Validate the generated response using guardrails.
    - Return the final ChatResponse.

Architecture Position:

    Chat Route
        │
        ▼
     RAGService
        │
        ├───────────────┬────────────────┬──────────────────┐
        │               │                │                  │
        ▼               ▼                ▼                  │
    Retriever       Reranker      RelevanceFilter          │
        │               │                │                  │
        └───────────────┴────────────────┘                  │
                        │                                   │
                        ▼                                   │
                Relevant Context                           │
                        │                                   │
                        ▼                                   │
                   LLMService                               │
                        │                                   │
                        ▼                                   │
                  Generated Answer                          │
                        │                                   │
                        ▼                                   │
                    Guardrail                               │
                        │                                   │
                        ▼                                   │
                  ChatResponse                              │

Design Principle:
    RAGService owns pipeline orchestration.

    Retriever:
        Finds candidate knowledge.

    Reranker:
        Orders retrieved candidates by relevance.

    RelevanceFilter:
        Determines which candidates are relevant enough
        to use.

    LLMService:
        Generates the final response.

    Guardrail:
        Validates the generated response before it is
        returned to the customer.

    The service does not contain HTTP-specific logic.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 2
    Reranking – Phase 1
    Guardrails – Phase 1
============================================================
"""

import logging

from app.models.chat import ChatRequest, ChatResponse
from app.rag.guardrails import Guardrail
from app.rag.relevance_filter import RelevanceFilter
from app.rag.reranker import Reranker
from app.rag.retriever import Retriever
from app.services.llm_service import LLMService


logger = logging.getLogger(__name__)


class RAGService:
    """
    Coordinates retrieval, reranking, relevance filtering,
    LLM generation, and response guardrails.
    """

    def __init__(
        self,
        retriever: Retriever,
        reranker: Reranker,
        relevance_filter: RelevanceFilter,
        llm_service: LLMService,
        guardrail: Guardrail,
    ) -> None:
        """
        Initialize the RAG service.

        Args:
            retriever:
                Retrieves candidate knowledge chunks.

            reranker:
                Orders retrieved candidates by relevance.

            relevance_filter:
                Determines which retrieved chunks
                are relevant enough to use.

            llm_service:
                Generates the final AI response.

            guardrail:
                Validates the generated response before
                returning it to the customer.
        """

        self.retriever = retriever
        self.reranker = reranker
        self.relevance_filter = relevance_filter
        self.llm_service = llm_service
        self.guardrail = guardrail

    async def generate_response(
        self,
        request: ChatRequest,
    ) -> ChatResponse:
        """
        Execute the complete RAG pipeline.

        Pipeline:

            Question
                ↓
            Retrieval
                ↓
            Reranking
                ↓
            Relevance Filtering
                ↓
            Abstention Check
                ↓
            Context Construction
                ↓
            LLM Generation
                ↓
            Guardrail Validation
                ↓
            Final Response

        Args:
            request:
                Validated customer chat request.

        Returns:
            ChatResponse containing the validated answer.
        """

        logger.info(
            "Starting RAG pipeline."
        )

        # ====================================================
        # Step 1: Retrieve candidate knowledge
        # ====================================================

        retrieved_results = (
            await self.retriever.retrieve_with_scores(
                query=request.message,
            )
        )

        logger.info(
            "Retrieved %d candidate chunks.",
            len(retrieved_results),
        )

        # ====================================================
        # Step 2: Rerank candidates
        # ====================================================

        reranked_results = self.reranker.rerank(
            retrieved_results,
        )

        logger.info(
            "Reranked %d candidate chunks.",
            len(reranked_results),
        )

        # ====================================================
        # Step 3: Filter candidates by relevance
        # ====================================================

        relevant_results = (
            self.relevance_filter.filter(
                reranked_results,
            )
        )

        logger.info(
            "Accepted %d relevant chunks.",
            len(relevant_results),
        )

        # ====================================================
        # Step 4: Handle retrieval failure
        # ====================================================

        if not relevant_results:

            logger.warning(
                "No sufficiently relevant knowledge found. "
                "Abstaining from LLM generation."
            )

            return ChatResponse(
                message=(
                    "I don't have enough information in the "
                    "available support documentation to answer "
                    "that question."
                )
            )

        # ====================================================
        # Step 5: Build LLM context
        # ====================================================

        context = [
            result["content"]
            for result in relevant_results
        ]

        logger.info(
            "Built LLM context from %d relevant chunks.",
            len(context),
        )

        # ====================================================
        # Step 6: Generate response
        # ====================================================

        response = (
            await self.llm_service.generate_response(
                request=request,
                context=context,
            )
        )

        logger.info(
            "LLM response generated successfully."
        )

        # ====================================================
        # Step 7: Validate response with guardrail
        # ====================================================

        validated_message = self.guardrail.validate(
            response.message,
        )

        logger.info(
            "LLM response passed guardrail validation."
        )

        # ====================================================
        # Step 8: Return final response
        # ====================================================

        return ChatResponse(
            message=validated_message,
        )