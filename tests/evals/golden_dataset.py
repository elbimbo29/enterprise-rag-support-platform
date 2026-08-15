
"""
============================================================
RAG Golden Evaluation Dataset

Purpose:
    Defines the ground-truth test cases used to evaluate
    retrieval quality.

Each test case contains:
    - A realistic customer question
    - The expected answer
    - The chunk(s) that should be retrieved

Sprint:
    RAG Evaluation – Phase 1
============================================================
"""


GOLDEN_DATASET = [
    {
        "id": "refund_international",
        "question": (
            "Can I get a refund for an international order?"
        ),
        "expected_answer": (
            "Yes. International orders are eligible for "
            "refunds within 30 days of the original purchase."
        ),
        "relevant_chunks": [2],
    },
    {
        "id": "refund_overseas",
        "question": (
            "Are overseas purchases covered by the refund policy?"
        ),
        "expected_answer": (
            "Yes. International orders are eligible for "
            "refunds within 30 days."
        ),
        "relevant_chunks": [2],
    },
    {
        "id": "shipping_fees",
        "question": (
            "Are international shipping fees refundable?"
        ),
        "expected_answer": (
            "No. Original shipping fees for international "
            "orders are non-refundable."
        ),
        "relevant_chunks": [2],
    },
    {
        "id": "refund_requirements",
        "question": (
            "What information do I need to request a refund?"
        ),
        "expected_answer": (
            "A refund request must include the customer's "
            "order number and the email address associated "
            "with the purchase."
        ),
        "relevant_chunks": [3],
    },
    {
        "id": "refund_processing",
        "question": (
            "How long does it take to process an approved refund?"
        ),
        "expected_answer": (
            "Approved refunds are normally processed within "
            "5-7 business days."
        ),
        "relevant_chunks": [3],
    },
    {
        "id": "refund_multiple_facts",
        "question": (
            "Can I get a refund for an international order, "
            "and what information do I need to provide?"
        ),
        "expected_answer": (
            "International orders are eligible for refunds "
            "within 30 days. The request must include the "
            "order number and the email address associated "
            "with the purchase."
        ),
        "relevant_chunks": [2, 3],
    },
    {
        "id": "refund_after_30_days",
        "question": (
            "Can I request a refund after 30 days?"
        ),
        "expected_answer": (
            "The policy states that customers may request "
            "a refund within 30 days of the original purchase."
        ),
        "relevant_chunks": [1],
    },
    {
        "id": "unknown_warranty",
        "question": (
            "What is the warranty period for the product?"
        ),
        "expected_answer": (
            "The provided knowledge base does not contain "
            "information about a product warranty period."
        ),
        "relevant_chunks": [],
    },
]