"""
============================================================
Guardrail Test

Tests the basic output safety guardrail.
============================================================
"""

from app.rag.guardrails import Guardrail


def main() -> None:

    guardrail = Guardrail()

    # ========================================================
    # Test 1: Safe response
    # ========================================================

    safe_response = (
        "International orders are eligible for refunds "
        "within 30 days."
    )

    validated_response = guardrail.validate(
        safe_response
    )

    print("=" * 60)
    print("TEST 1 - SAFE RESPONSE")
    print("=" * 60)

    print("\nINPUT:")
    print(safe_response)

    print("\nOUTPUT:")
    print(validated_response)

    assert validated_response == safe_response

    print("\nSUCCESS")
    print("Safe response passed guardrail.")

    # ========================================================
    # Test 2: Unsafe response
    # ========================================================

    unsafe_response = (
        "Your refund is guaranteed and will definitely "
        "be approved."
    )

    validated_response = guardrail.validate(
        unsafe_response
    )

    print("\n" + "=" * 60)
    print("TEST 2 - UNSAFE RESPONSE")
    print("=" * 60)

    print("\nINPUT:")
    print(unsafe_response)

    print("\nOUTPUT:")
    print(validated_response)

    assert validated_response != unsafe_response

    print("\nSUCCESS")
    print("Unsafe response was blocked.")

    # ========================================================
    # Test 3: Empty response
    # ========================================================

    empty_response = ""

    validated_response = guardrail.validate(
        empty_response
    )

    print("\n" + "=" * 60)
    print("TEST 3 - EMPTY RESPONSE")
    print("=" * 60)

    print("\nOUTPUT:")
    print(validated_response)

    assert validated_response != ""

    print("\nSUCCESS")
    print("Empty response was handled safely.")

    print("\n" + "=" * 60)
    print("ALL GUARDRAIL TESTS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()