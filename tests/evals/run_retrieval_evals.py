"""
============================================================
Real RAG Retrieval Evaluation

Purpose:
    Evaluate the real RAG retriever against the golden
    evaluation dataset.

Metrics:
    - Recall@1
    - Recall@3
    - Recall@5

Architecture:

    Golden Dataset
          │
          ▼
       Question
          │
          ▼
      Retriever
          │
          ▼
       ChromaDB
          │
          ▼
    Retrieved Chunk IDs
          │
          ▼
       Recall@K

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation
============================================================
"""

import asyncio

from app.rag.embeddings import EmbeddingService
from app.rag.retriever import Retriever
from app.rag.vector_store import VectorStore
from tests.evals.golden_dataset import GOLDEN_DATASET



def calculate_recall_at_k(
    relevant_chunks: list[int],
    retrieved_chunks: list[int],
    k: int,
) -> float:
    """
    Calculate Recall@K.

    Recall@K measures how many of the relevant chunks
    were retrieved within the top K results.

    Formula:

        Recall@K =
            relevant chunks retrieved in top K
            --------------------------------
            total relevant chunks
    """

    if not relevant_chunks:
        return 1.0

    retrieved_at_k = set(
        retrieved_chunks[:k]
    )

    relevant = set(
        relevant_chunks
    )

    hits = len(
        relevant.intersection(
            retrieved_at_k
        )
    )

    return hits / len(relevant)


async def main() -> None:
    """
    Run retrieval evaluation against the real RAG system.
    """

    print("=" * 60)
    print("REAL RAG RETRIEVAL EVALUATION")
    print("=" * 60)

    embedding_service = EmbeddingService()

    vector_store = VectorStore()

    retriever = Retriever(
        embedding_service=embedding_service,
        vector_store=vector_store,
        top_k=5,
    )

    recall_at_1_scores = []
    recall_at_3_scores = []
    recall_at_5_scores = []

    for index, test_case in enumerate(
        GOLDEN_DATASET,
        start=1,
    ):

        question = test_case["question"]

        expected_chunks = test_case[
            "relevant_chunks"
        ]

        results = await retriever.retrieve_with_metadata(
            question
        )

        retrieved_chunks = [
            result["chunk_id"]
            for result in results
        ]

        recall_1 = calculate_recall_at_k(
            expected_chunks,
            retrieved_chunks,
            1,
        )

        recall_3 = calculate_recall_at_k(
            expected_chunks,
            retrieved_chunks,
            3,
        )

        recall_5 = calculate_recall_at_k(
            expected_chunks,
            retrieved_chunks,
            5,
        )

        recall_at_1_scores.append(
            recall_1
        )

        recall_at_3_scores.append(
            recall_3
        )

        recall_at_5_scores.append(
            recall_5
        )

        print()
        print("=" * 60)
        print(f"TEST {index}")
        print("=" * 60)

        print(
            f"ID: {test_case['id']}"
        )

        print(
            f"QUESTION:\n{question}"
        )

        print(
            f"\nEXPECTED CHUNKS: "
            f"{expected_chunks}"
        )

        print(
            f"RETRIEVED CHUNKS: "
            f"{retrieved_chunks}"
        )

        print(
            f"\nRecall@1: {recall_1:.2f}"
        )

        print(
            f"Recall@3: {recall_3:.2f}"
        )

        print(
            f"Recall@5: {recall_5:.2f}"
        )

    # --------------------------------------------------------
    # Calculate overall scores
    # --------------------------------------------------------

    total_tests = len(GOLDEN_DATASET)

    average_recall_1 = (
        sum(recall_at_1_scores)
        / total_tests
    )

    average_recall_3 = (
        sum(recall_at_3_scores)
        / total_tests
    )

    average_recall_5 = (
        sum(recall_at_5_scores)
        / total_tests
    )

    print()
    print("=" * 60)
    print("OVERALL RESULTS")
    print("=" * 60)

    print(
        f"Recall@1: {average_recall_1:.2f}"
    )

    print(
        f"Recall@3: {average_recall_3:.2f}"
    )

    print(
        f"Recall@5: {average_recall_5:.2f}"
    )

    print()
    print("RETRIEVAL EVALUATION COMPLETE")


if __name__ == "__main__":
    asyncio.run(main())