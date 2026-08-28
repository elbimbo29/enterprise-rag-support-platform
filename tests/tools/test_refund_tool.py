from app.tools.refund_tool import request_refund


def main() -> None:

    print("=" * 60)
    print("REFUND TOOL TEST")
    print("=" * 60)

    result = request_refund(
        order_id="12345",
        reason="Damaged item",
    )

    print("REFUND:")
    print(result)


if __name__ == "__main__":
    main()