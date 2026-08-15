
"""
============================================================
RAG Retrieval Evaluation

Purpose:
    Evaluates retrieval quality against the golden dataset.

Primary metric:
    Recall@K

Recall@K measures whether the retriever successfully
returned the chunks required to answer a question within
the top K retrieved results.

Sprint:
    RAG Evaluation – Phase 1
============================================================
"""


def calculate_recall_at_k(
    relevant_chunks: list[int],
    retrieved_chunks: list[int],
    k: int,
) -> float:
    """
    Calculate Recall@K for a single evaluation case.

    Args:
        relevant_chunks:
            Chunk IDs that are expected to be retrieved.

        retrieved_chunks:
            Chunk IDs returned by the retriever.

        k:
            Number of top results considered.

    Returns:
        Recall@K score between 0.0 and 1.0.
    """

    if not relevant_chunks:
        return 0.0

    top_k = retrieved_chunks[:k]

    relevant_set = set(relevant_chunks)
    retrieved_set = set(top_k)

    retrieved_relevant = relevant_set.intersection(
        retrieved_set
    )

    return len(retrieved_relevant) / len(relevant_set)
