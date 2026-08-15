"""
============================================================
RAG Threshold Evaluation Runner

Purpose:
    Collect raw retrieval distances for known and unknown
    questions before selecting a relevance threshold.

Important:
    This evaluator does NOT choose or enforce a threshold.

    We measure first.
    We configure second.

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


async def main() -> None:

    embedding_service = EmbeddingService()

    vector_store = VectorStore()

    retriever = Retriever(
        embedding_service=embedding_service,
        vector_store=vector_store,
        top_k=3,
    )

    print("=" * 60)
    print("RAG THRESHOLD EVALUATION")
    print("=" * 60)

    for index, test_case in enumerate(
        THRESHOLD_EVAL_DATASET,
        start=1,
    ):

        print()
        print("=" * 60)
        print(f"TEST {index}")
        print("=" * 60)

        print(
            f"ID: {test_case['id']}"
        )

        print(
            f"TYPE: "
            f"{'KNOWN' if test_case['expected_retrieval'] else 'UNKNOWN'}"
        )

        print(
            f"QUESTION:\n"
            f"{test_case['question']}"
        )

        results = await retriever.retrieve_with_metadata(
            query=test_case["question"],
        )

        if not results:
            print("\nNO RESULTS")
            continue

        best_result = results[0]

        print()
        print(
            f"BEST CHUNK: "
            f"{best_result['chunk_id']}"
        )

        print(
            f"BEST DISTANCE: "
            f"{best_result['distance']:.6f}"
        )

        print()
        print("ALL RESULTS:")

        for result in results:

            print(
                f"  Chunk {result['chunk_id']}: "
                f"{result['distance']:.6f}"
            )

    print()
    print("=" * 60)
    print("THRESHOLD DATA COLLECTION COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())