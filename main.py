"""Last Cookie Excuse: writes one funny excuse line to /output/entry.txt."""

import os

LINE = "I ate the last cookie because it made eye contact first; at Christmas, that's a contract."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
