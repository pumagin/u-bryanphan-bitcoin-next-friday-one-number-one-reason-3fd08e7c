import os

ENTRY = (
    "BTC closes Friday, Dec 18 at $48,900: spot ETF inflows just snapped "
    "a six-week outflow streak, and that returning institutional bid "
    "carries the bounce higher."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
