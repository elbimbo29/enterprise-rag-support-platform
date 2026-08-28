"""
============================================================
Retrieval Evaluation Metric Tests

Purpose:
    Verify Recall@K calculations independently of the
    actual RAG retriever.

Sprint:
    RAG Evaluation – Phase 1
============================================================
"""

from tests.evals.retrieval_eval import calculate_recall_at_k


def main() -> None:

    print("=" * 60)
    print("RECALL@K TESTS")
    print("=" * 60)

    # --------------------------------------------------------
    # Test 1: Perfect retrieval
    # --------------------------------------------------------

    score = calculate_recall_at_k(
        relevant_chunks=[2],
        retrieved_chunks=[2, 3, 1],
        k=3,
    )

    print("\nTEST 1 - Perfect retrieval")
    print(f"Recall@3: {score}")

    assert score == 1.0

    # --------------------------------------------------------
    # Test 2: Relevant chunk not retrieved
    # --------------------------------------------------------

    score = calculate_recall_at_k(
        relevant_chunks=[2],
        retrieved_chunks=[1, 3, 4],
        k=3,
    )

    print("\nTEST 2 - Missed relevant chunk")
    print(f"Recall@3: {score}")

    assert score == 0.0

    # --------------------------------------------------------
    # Test 3: Multiple relevant chunks
    # --------------------------------------------------------

    score = calculate_recall_at_k(
        relevant_chunks=[2, 3],
        retrieved_chunks=[2, 1, 4],
        k=3,
    )

    print("\nTEST 3 - Partial multi-chunk retrieval")
    print(f"Recall@3: {score}")

    assert score == 0.5

    # --------------------------------------------------------
    # Test 4: All relevant chunks retrieved
    # --------------------------------------------------------

    score = calculate_recall_at_k(
        relevant_chunks=[2, 3],
        retrieved_chunks=[2, 3, 1],
        k=3,
    )

    print("\nTEST 4 - Complete multi-chunk retrieval")
    print(f"Recall@3: {score}")

    assert score == 1.0

    print("\n" + "=" * 60)
    print("ALL RECALL@K TESTS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()
