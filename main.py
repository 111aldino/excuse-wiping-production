#!/usr/bin/env python3
"""Writes the one-line excuse to /output/entry.txt (deterministic)."""
from pathlib import Path

ENTRY = "Okay, good news: the backup works perfectly. It just backed up the database right after I dropped it."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
