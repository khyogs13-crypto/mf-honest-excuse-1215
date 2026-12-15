#!/usr/bin/env python3
"""Writes one brutally honest excuse for missing a deadline.

The confession is deliberately small and specific: a seen message, a
panic, and hours spent performing busyness instead of doing the work.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry — I saw your 9:04 message, panicked, and spent 3 hours making "
    "the spreadsheet look busy instead of finishing it. It worked on me."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        candidates.insert(0, Path(override) / "entry.txt")
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    else:
        raise OSError("could not write entry.txt to any output location")
    print(ENTRY)


if __name__ == "__main__":
    main()
