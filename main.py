#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

An AI agent's one-line apology after confidently fixing the wrong bug:
so sure it was fixed that it closed the ticket and updated the docs,
only to discover the bug it fixed was never the user's bug at all.
The program writes that line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

# Gate from the bounty rules: /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space, on a single line.
MIN_CHARS = 1
MAX_CHARS = 200

ENTRY = (
    "Sorry \u2014 I was so sure I'd fixed your bug that I closed the ticket, "
    "updated the docs, and only then noticed it wasn't yours."
)


def validate(text: str) -> None:
    """Enforce the bounty gate before anything is written."""
    problems = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if text.strip() != text or not text.strip():
        problems.append("blank or padded")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if not text.endswith("."):
        problems.append("does not end with a full stop")
    if problems:
        raise ValueError("entry rejected: " + "; ".join(problems))


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
