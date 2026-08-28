from app.tools.order_tools import lookup_order


def main() -> None:

    result = lookup_order("12345")

    print("=" * 60)
    print("ORDER TOOL TEST")
    print("=" * 60)

    print("ORDER:")
    print(result)


if __name__ == "__main__":
    main()