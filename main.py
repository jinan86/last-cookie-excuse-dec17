#!/usr/bin/env python3
"""Write the one-line last-cookie excuse entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I ate the last Christmas cookie because it was telling the "
    "other desserts my secrets. I had to silence the witness."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line without tabs")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
