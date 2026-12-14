#!/usr/bin/env python3
"""The Honest Excuse — write one line to entry.txt.

The line is the excuse given to a boss for a missed deadline: a dated,
escalating confession (Tuesday's status update, Wednesday's self-belief,
this morning's unopened file) that owns the miss and names a new time.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — Tuesday I called it nearly done in the status update, "
    "Wednesday I believed my own update, and this morning I opened the "
    "file and found it hadn't been informed. Real version by 4."
)


def main() -> None:
    # Tested revision: "called it" keeps the confession boss-acceptable
    # (no admitted stagecraft), and an empty env var must not redirect
    # the entry into the working directory.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
