#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a neglected
houseplant leaves for the person who forgot to water it.
Deterministic: the same line every run.
"""

import os

LINE = (
    "No rush at all \u2014 I'll just wait here, leaves drooping, "
    "soil turned to dust, keeping count of every single day you forgot me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
