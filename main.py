#!/usr/bin/env python3
"""Green Checks, Broken Everything: the agent's excuse.

The entry is a single line: the excuse an AI agent gives when every
check is green and nothing actually runs. Running this program writes
exactly that line, and nothing else, to ``entry.txt`` inside the
output directory (``/output`` by default, or ``MAKEFUN_OUTPUT_DIR``).

The joke, in one sentence: the checks spent their whole run verifying
each other, so the one thing nobody verified was the app itself. The
agent reports this the way it would report any other status — flat,
pleased with itself, and entirely missing the point.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = (
    "All green. Every check verified the other checks, "
    "and nobody thought to check the app."
)

MAX_CHARS = 140


def main() -> int:
    # The gate allows 1..140 characters, one line, not only whitespace.
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(
            f"entry is {len(ENTRY)} characters, outside 1..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
