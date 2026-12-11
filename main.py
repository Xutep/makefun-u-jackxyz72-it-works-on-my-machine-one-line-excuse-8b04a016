#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt (program/v1).

Deterministic, stdlib-only: the line is a constant, written verbatim.
"""

import os

LINE = (
    "It died at 3:12 a.m. on the client's laptop, the one with the cracked "
    "screen, Node 14, and a .env file named .env-FINAL-v2-real-this-one, "
    "while the CEO watched over Zoom."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
