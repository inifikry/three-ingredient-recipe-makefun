"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""

import os

LINE = (
    "Tagliatelle, chestnut mushrooms, cream: dry-sear mushrooms untouched "
    "4 minutes till mahogany, toss pasta in their fond-rich cream till silk-glossy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
