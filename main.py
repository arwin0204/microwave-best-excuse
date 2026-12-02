#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun bounty entry.

Writes a single one-line excuse, in the microwave's own voice, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``),
then validates the gate inside the program itself:

* UTF-8 text, 1-280 characters
* not only whitespace
* exactly one line (no newline inside the text)
"""

import os
import sys

ENTRY = (
    "I've been spinning for three minutes and your soup is still cold "
    "\u2014 at this point I'm less a microwave and more a very expensive "
    "plate spinner."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing junk."""
    if not (1 <= len(text) <= 280):
        raise SystemExit(
            f"gate failed: entry is {len(text)} characters, must be 1-280"
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    text.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # One line, no trailing newline: the file is the entry, byte for byte.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != ENTRY:
        raise SystemExit("gate failed: written entry differs from ENTRY")
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
