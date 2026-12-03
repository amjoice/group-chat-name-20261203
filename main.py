"""Name the Group Chat Between You and the Judge AI — one group chat name.

Writes the entry text to /output/entry.txt for the make.fun program/v1 grader.
Standard library only; deterministic (same output every run).
"""

import os

ENTRY = "A/B Testing My Feelings"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
