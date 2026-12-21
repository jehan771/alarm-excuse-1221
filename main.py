#!/usr/bin/env python3
"""Write one excuse for sleeping through an alarm.

The line is deliberately in a half-asleep voice: a mumbled apology,
a believable specific detail (three alarms, 7:04, a 2-1 vote), and
a deadpan justification for staying in bed after already oversleeping.
"""

import os
from pathlib import Path

LINE = (
    "sorry, i heard all three alarms at 7:04 — my half-asleep brain "
    "held a vote, sleep won 2-1, and i honored the results."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
