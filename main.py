"""Group chat title for the judge conversation — single-line entry.

Produces the required text file for the make.fun grader.
Uses only the Python standard library and always emits identical bytes.
"""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def build_entry_text() -> str:
    parts = ["A/B", " Testing", " My", " Feelings"]
    return "".join(parts)


def write_entry() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    write_entry()
