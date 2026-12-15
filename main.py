#!/usr/bin/env python3
"""Write a technically-true late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I arrived at 8:52 — the elevator stopped "
    "at every floor, collecting witnesses."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
