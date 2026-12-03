#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes the houseplant's single text message to /output/entry.txt.
"""
import os

LINE = "You watered the plastic plant twice this week; I watched from cracked soil, quietly drafting my will."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
