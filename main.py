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


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(
            f"entry must be 1-120 characters, got {len(text)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
