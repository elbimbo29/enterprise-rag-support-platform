"""
============================================================
RAG Relevance Filter

Purpose:
    Determines whether retrieved document chunks are
    relevant enough to be passed to the generation layer.

Responsibilities:
    - Evaluate vector-search distances.
    - Apply the configured retrieval threshold.
    - Accept or reject retrieved chunks.
    - Prevent weak retrieval results from reaching the LLM.

Architecture Position:

    User Question
         │
         ▼
      Retriever
         │
         ▼
    Retrieved Results
         │
         ▼
    Relevance Filter
         │
         ├── Relevant
         │      │
         │      ▼
         │   LLMService
         │
         └── Not Relevant
                │
                ▼
             Abstain

Design Principle:
    The relevance filter contains retrieval-quality logic,
    but does not perform vector search or LLM generation.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 2
============================================================
"""

import logging


logger = logging.getLogger(__name__)


class RelevanceFilter:
    """
    Determines whether retrieved chunks pass the
    configured semantic-distance threshold.
    """

    def __init__(
        self,
        threshold: float = 0.90,
    ) -> None:
        """
        Initialize the relevance filter.

        Args:
            threshold:
                Maximum acceptable vector distance.

                Lower distance means stronger semantic
                similarity.

                A result is considered relevant when:

                    distance <= threshold
        """

        if threshold <= 0:
            raise ValueError(
                "threshold must be greater than zero."
            )

        self.threshold = threshold

        logger.info(
            "Relevance filter initialized with threshold: %.3f",
            threshold,
        )

    def filter(
        self,
        results: list[dict],
    ) -> list[dict]:
        """
        Return only results that pass the relevance threshold.

        Args:
            results:
                Retrieved results containing:

                {
                    "chunk_id": int,
                    "content": str,
                    "distance": float
                }

        Returns:
            Relevant retrieved results.
        """

        if not results:
            logger.info(
                "No retrieval results available for filtering."
            )

            return []

        relevant_results = [
            result
            for result in results
            if result["distance"] <= self.threshold
        ]

        logger.info(
            "Relevance filtering: %d/%d results accepted.",
            len(relevant_results),
            len(results),
        )

        return relevant_results

    def is_relevant(
        self,
        result: dict,
    ) -> bool:
        """
        Determine whether a single retrieval result
        passes the relevance threshold.

        Args:
            result:
                Retrieval result containing a distance.

        Returns:
            True when the result passes the threshold.
        """

        return result["distance"] <= self.threshold