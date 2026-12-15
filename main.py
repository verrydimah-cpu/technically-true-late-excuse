#!/usr/bin/env python3
"""Write a technically-true late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I was here at 8:52 — the elevator insisted on stopping "
    "at every floor to pick up witnesses."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
