from app.tools.registry import execute_tool


def main() -> None:

    print("=" * 60)
    print("TOOL REGISTRY TEST")
    print("=" * 60)

    print("\n1. LOOKUP ORDER")

    result = execute_tool(
        "lookup_order",
        {
            "order_id": "12345",
        },
    )

    print(result)

    print("\n2. TRACK ORDER")

    result = execute_tool(
        "track_order",
        {
            "order_id": "12345",
        },
    )

    print(result)

    print("\n3. REQUEST REFUND")

    result = execute_tool(
        "request_refund",
        {
            "order_id": "12345",
            "reason": "Damaged item",
        },
    )

    print(result)


if __name__ == "__main__":
    main()

    print()
print("4. UNKNOWN TOOL")

result = execute_tool(
    tool_name="cancel_order",
    arguments={
        "order_id": "12345",
    },
)

print("  ", result)