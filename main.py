#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
gives for opening 47 browser tabs to fix a single typo.

Python 3.13, standard library only.
"""

import os

ENTRY = "I fixed the typo in tab 1. Tabs 2 through 47 are the appeal process."


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > 200 or "\n" in line:
        raise ValueError("entry must be one line of 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
