#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest.

Writes a single line (at most 160 characters) naming Santa's backup
reindeer to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default
``/output``). Standard library only; no network access.
"""

import os
import sys
from pathlib import Path

# The whole entry. Donut is the spare: like a donut spare tire, he is
# smaller than the regular nine, rated 50 miles at 50 mph, wobbles from
# the start, and is never meant to carry the whole trip.
LINE = (
    "Donut, Santa's backup reindeer: smaller than the other nine, "
    "rated 50 miles at 50 mph, and already wobbling — built to limp "
    "home, not save Christmas."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Fail loudly rather than submit an invalid entry."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(LINE + "\n", encoding="utf-8")
    print(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
