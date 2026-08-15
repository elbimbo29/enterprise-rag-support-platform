"""
============================================================
Relevance Filter Tests

Purpose:
    Verify that retrieval results are correctly accepted
    or rejected based on the configured distance threshold.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 2
============================================================
"""

from app.rag.relevance_filter import RelevanceFilter


def main() -> None:

    relevance_filter = RelevanceFilter(
        threshold=0.90,
    )

    results = [
        {
            "chunk_id": 2,
            "content": "International orders are eligible for refunds.",
            "distance": 0.638162,
        },
        {
            "chunk_id": 3,
            "content": "Refund requests require an order number.",
            "distance": 0.856719,
        },
        {
            "chunk_id": 1,
            "content": "Refund policy.",
            "distance": 1.142457,
        },
    ]

    filtered_results = relevance_filter.filter(
        results
    )

    print("=" * 60)
    print("RELEVANCE FILTER TEST")
    print("=" * 60)

    print()
    print("THRESHOLD:")
    print(relevance_filter.threshold)

    print()
    print("INPUT RESULTS:")
    print(len(results))

    print()
    print("ACCEPTED RESULTS:")
    print(len(filtered_results))

    print()

    for result in filtered_results:
        print(
            f"Chunk {result['chunk_id']}: "
            f"distance={result['distance']}"
        )

    assert len(filtered_results) == 2

    assert (
        filtered_results[0]["chunk_id"]
        == 2
    )

    assert (
        filtered_results[1]["chunk_id"]
        == 3
    )

    print()
    print("SUCCESS")
    print(
        "Relevance filter correctly rejected "
        "results above the threshold."
    )


if __name__ == "__main__":
    main()