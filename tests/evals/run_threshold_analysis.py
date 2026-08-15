"""
============================================================
RAG Threshold Analysis

Purpose:
    Evaluate multiple retrieval-distance thresholds against
    known and unknown questions.

Lower Chroma distance = better semantic match.

For KNOWN questions:
    A result should be accepted.

For UNKNOWN questions:
    A result should be rejected.

This script does NOT modify the production retriever.
It is an evaluation tool only.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 2
============================================================
"""

import asyncio

from app.rag.embeddings import EmbeddingService
from app.rag.retriever import Retriever
from app.rag.vector_store import VectorStore

from tests.evals.threshold_dataset import (
    THRESHOLD_EVAL_DATASET,
)


# Candidate thresholds to evaluate.
CANDIDATE_THRESHOLDS = [
    0.80,
    0.85,
    0.90,
    0.95,
    1.00,
    1.05,
    1.10,
]


async def main() -> None:

    embedding_service = EmbeddingService()

    vector_store = VectorStore()

    retriever = Retriever(
        embedding_service=embedding_service,
        vector_store=vector_store,
        top_k=3,
    )

    # --------------------------------------------------------
    # Collect best distances first.
    # --------------------------------------------------------

    evaluations = []

    for test_case in THRESHOLD_EVAL_DATASET:

        results = await retriever.retrieve_with_metadata(
            query=test_case["question"],
        )

        if results:
            best_distance = results[0]["distance"]
        else:
            best_distance = float("inf")

        evaluations.append(
            {
                "id": test_case["id"],
                "expected_retrieval": (
                    test_case["expected_retrieval"]
                ),
                "best_distance": best_distance,
            }
        )

    # --------------------------------------------------------
    # Evaluate every candidate threshold.
    # --------------------------------------------------------

    print("=" * 60)
    print("RAG THRESHOLD ANALYSIS")
    print("=" * 60)

    print()
    print(
        f"{'Threshold':<12}"
        f"{'Known Recall':<18}"
        f"{'Unknown Rejection':<20}"
        f"{'Overall Accuracy':<18}"
    )

    print("-" * 68)

    for threshold in CANDIDATE_THRESHOLDS:

        known_total = 0
        known_correct = 0

        unknown_total = 0
        unknown_correct = 0

        for evaluation in evaluations:

            accepted = (
                evaluation["best_distance"]
                <= threshold
            )

            expected_retrieval = (
                evaluation["expected_retrieval"]
            )

            if expected_retrieval:

                known_total += 1

                if accepted:
                    known_correct += 1

            else:

                unknown_total += 1

                if not accepted:
                    unknown_correct += 1

        known_recall = (
            known_correct / known_total
            if known_total
            else 0.0
        )

        unknown_rejection = (
            unknown_correct / unknown_total
            if unknown_total
            else 0.0
        )

        total_correct = (
            known_correct +
            unknown_correct
        )

        total_cases = (
            known_total +
            unknown_total
        )

        accuracy = (
            total_correct / total_cases
            if total_cases
            else 0.0
        )

        print(
            f"{threshold:<12.2f}"
            f"{known_correct}/{known_total}"
            f" ({known_recall:.2%})"
            f"       "
            f"{unknown_correct}/{unknown_total}"
            f" ({unknown_rejection:.2%})"
            f"       "
            f"{accuracy:.2%}"
        )

    print()
    print("=" * 60)
    print("THRESHOLD ANALYSIS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())