"""
============================================================
Golden Dataset Test

Purpose:
    Validate and inspect the RAG golden evaluation dataset.

Sprint:
    RAG Evaluation – Phase 1
============================================================
"""

from tests.evals.golden_dataset import GOLDEN_DATASET


def main() -> None:
    print("=" * 60)
    print("RAG GOLDEN EVALUATION DATASET")
    print("=" * 60)

    print(f"\nNumber of test cases: {len(GOLDEN_DATASET)}")

    for index, case in enumerate(GOLDEN_DATASET, start=1):
        print("\n" + "=" * 60)
        print(f"TEST CASE {index}")
        print("=" * 60)

        print(f"ID:")
        print(case["id"])

        print("\nQUESTION:")
        print(case["question"])

        print("\nEXPECTED ANSWER:")
        print(case["expected_answer"])

        print("\nRELEVANT CHUNKS:")
        print(case["relevant_chunks"])


if __name__ == "__main__":
    main()
