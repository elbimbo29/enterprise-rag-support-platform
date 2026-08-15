"""
============================================================
RAG Threshold Evaluation Dataset

Purpose:
    Provides known-answerable and unknown questions for
    evaluating retrieval relevance thresholds.

Design:
    KNOWN questions should have relevant chunks.
    UNKNOWN questions should have no relevant chunks.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
    RAG Evaluation – Phase 2
============================================================
"""

THRESHOLD_EVAL_DATASET = [

    # ========================================================
    # KNOWN QUESTIONS
    # ========================================================

    {
        "id": "known_refund_international",
        "question": "Can I get a refund for an international order?",
        "expected_chunks": [2],
        "expected_retrieval": True,
    },

    {
        "id": "known_refund_overseas",
        "question": "Are overseas purchases covered by the refund policy?",
        "expected_chunks": [2],
        "expected_retrieval": True,
    },

    {
        "id": "known_shipping_fees",
        "question": "Are international shipping fees refundable?",
        "expected_chunks": [2],
        "expected_retrieval": True,
    },

    {
        "id": "known_refund_requirements",
        "question": "What information do I need to request a refund?",
        "expected_chunks": [3],
        "expected_retrieval": True,
    },

    {
        "id": "known_refund_processing",
        "question": "How long does it take to process an approved refund?",
        "expected_chunks": [3],
        "expected_retrieval": True,
    },

    {
        "id": "known_refund_after_30_days",
        "question": "Can I request a refund after 30 days?",
        "expected_chunks": [1],
        "expected_retrieval": True,
    },

    {
        "id": "known_refund_multiple_facts",
        "question": (
            "Can I get a refund for an international order, "
            "and what information do I need to provide?"
        ),
        "expected_chunks": [2, 3],
        "expected_retrieval": True,
    },

    # ========================================================
    # UNKNOWN QUESTIONS
    # ========================================================

    {
        "id": "unknown_warranty",
        "question": "What is the warranty period for the product?",
        "expected_chunks": [],
        "expected_retrieval": False,
    },

    {
        "id": "unknown_tracking",
        "question": "How can I track my order?",
        "expected_chunks": [],
        "expected_retrieval": False,
    },

    {
        "id": "unknown_cancellation",
        "question": "What is the order cancellation policy?",
        "expected_chunks": [],
        "expected_retrieval": False,
    },

    {
        "id": "unknown_exchange",
        "question": "Can I exchange a product?",
        "expected_chunks": [],
        "expected_retrieval": False,
    },

    {
        "id": "unknown_payment_methods",
        "question": "What payment methods are supported?",
        "expected_chunks": [],
        "expected_retrieval": False,
    },
]