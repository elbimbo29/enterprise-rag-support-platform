"""
============================================================
Reranker

Purpose:
    Reorders retrieved document chunks according to their
    relevance scores.

Responsibilities:
    - Accept retrieved chunks with similarity distances.
    - Convert distance into a relevance score.
    - Rank results from most relevant to least relevant.
    - Preserve chunk metadata for downstream processing.

Architecture Position:

    User Question
         │
         ▼
      Retriever
         │
         ▼
    Candidate Chunks
         │
         ▼
      Reranker
         │
         ▼
    Ranked Chunks
         │
         ▼
   Relevance Filter
         │
         ▼
        LLM

Design Principle:
    Retrieval finds candidate documents.
    Reranking orders those candidates.
    The reranker does not generate answers.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 1
============================================================
"""

import logging


logger = logging.getLogger(__name__)


class Reranker:
    """
    Reorders retrieved chunks according to vector distance.

    Lower distance means greater semantic similarity.
    """

    def rerank(
        self,
        results: list[dict],
        top_k: int | None = None,
    ) -> list[dict]:
        """
        Rerank retrieved results.

        Args:
            results:
                Retrieved chunks containing metadata such as:

                {
                    "chunk_id": int,
                    "content": str,
                    "distance": float
                }

            top_k:
                Optional maximum number of results to return.

        Returns:
            Results ordered from most relevant to least relevant.
        """

        if not results:
            return []

        # ----------------------------------------------------
        # Validate results
        # ----------------------------------------------------

        for result in results:
            if "distance" not in result:
                raise ValueError(
                    "Each result must contain a distance."
                )

        # ----------------------------------------------------
        # Rank by distance
        #
        # Lower distance = higher relevance
        # ----------------------------------------------------

        ranked_results = sorted(
            results,
            key=lambda result: result["distance"],
        )

        # ----------------------------------------------------
        # Limit results if requested
        # ----------------------------------------------------

        if top_k is not None:

            if top_k <= 0:
                raise ValueError(
                    "top_k must be greater than zero."
                )

            ranked_results = ranked_results[:top_k]

        logger.info(
            "Reranked %d results.",
            len(ranked_results),
        )

        return ranked_results