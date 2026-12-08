#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt.

Standard library only. No network access, no local module imports,
no hardcoded font or asset paths, no reads outside this file.
"""

from pathlib import Path

LINE = (
    "Call the one person who still believes in you "
    "and borrow their belief until yours comes back."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_LEN = 120  # bounty cap: the advice line must be 1-120 characters


def main() -> None:
    # The bounty caps the line at 120 characters; keep the check
    # next to the value it guards so a future edit cannot drift.
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-120 characters, got {len(text)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    # One line, one file, no trailing spaces — the grader reads it raw.


if __name__ == "__main__":
    main()
