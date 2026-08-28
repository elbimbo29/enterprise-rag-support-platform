from app.tools.tracking_tool import track_order


def main() -> None:

    print("=" * 60)
    print("TRACKING TOOL TEST")
    print("=" * 60)

    result = track_order("12345")

    print("ORDER:")
    print(result)


if __name__ == "__main__":
    main()