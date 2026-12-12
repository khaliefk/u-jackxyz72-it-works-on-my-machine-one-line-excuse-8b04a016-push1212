#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt (fallback ./entry.txt)."""

import os
import sys

# The excuse, built from its four load-bearing parts:
CHECKED = "I checked the test text on my phone, not its 'All users' audience"
HOUR = "2:13 a.m."
BLAST = "'asdf test pls ignore' woke 41,208 people"
TWIST = "and 312 texted back 'ignored.'"

ENTRY = f"Because {CHECKED}, so at {HOUR} {BLAST} {TWIST}"
MAX_CHARS = 200


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap is {MAX_CHARS}")
    if "  " in entry:
        raise ValueError("entry contains a double space")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry contains a control character")
    if not entry.endswith((".", ".'")):
        raise ValueError("entry must end with a period")
    positions = [entry.index(part) for part in (CHECKED, HOUR, BLAST, TWIST)]
    if positions != sorted(positions):
        raise ValueError("entry segments are out of order")


def main() -> int:
    validate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"entry ready: {len(ENTRY)} chars at {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
