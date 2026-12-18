#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes a single sentence to /output/entry.txt."""

import os

LINE = (
    "I opened the fridge at midnight for water and interrupted my "
    "leftovers' intervention; only the expired yogurt still believed in me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
