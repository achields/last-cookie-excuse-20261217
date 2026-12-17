#!/usr/bin/env python3
"""Entry for Last Cookie Excuse: A One-Line Comedy Bout on make.fun.

Writes one funny line (at most 120 characters): an excuse for eating
the last Christmas cookie, to entry.txt in the output directory.
Standard library only; no network.
"""
import os
from pathlib import Path

ENTRY = "I ate the last cookie so no one else would carry the guilt. You're welcome."


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if "http://" in ENTRY or "https://" in ENTRY or "www." in ENTRY:
        raise ValueError("entry must contain no links")
    ENTRY.encode("utf-8").decode("utf-8")  # must be clean UTF-8
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
