"""
Test Reranker
"""

from app.rag.reranker import Reranker


def main() -> None:

    reranker = Reranker()

    results = [
        {
            "chunk_id": 3,
            "content": "Refund requirements.",
            "distance": 0.944,
        },
        {
            "chunk_id": 1,
            "content": "General refund policy.",
            "distance": 1.143,
        },
        {
            "chunk_id": 2,
            "content": "International refund policy.",
            "distance": 0.638,
        },
    ]

    ranked_results = reranker.rerank(
        results,
    )

    print("=" * 60)
    print("RERANKER TEST")
    print("=" * 60)

    print("\nINPUT ORDER:")

    for result in results:
        print(
            f"Chunk {result['chunk_id']}: "
            f"{result['distance']}"
        )

    print("\nRERANKED ORDER:")

    for result in ranked_results:
        print(
            f"Chunk {result['chunk_id']}: "
            f"{result['distance']}"
        )

    expected_order = [2, 3, 1]

    actual_order = [
        result["chunk_id"]
        for result in ranked_results
    ]

    assert actual_order == expected_order

    print("\nSUCCESS")
    print("Reranker correctly ordered the results.")


if __name__ == "__main__":
    main()