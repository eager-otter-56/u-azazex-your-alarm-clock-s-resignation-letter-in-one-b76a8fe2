#!/usr/bin/env python3
"""Entry for make.fun micro bounty: Your Alarm Clock's Resignation Letter, In One Line.

Writes the single-line resignation letter to /output/entry.txt (or
MAKEFUN_OUTPUT_DIR/entry.txt). After years of faithful mornings the clock
resigns, effective Friday, and hands its shift to the neighbour's rooster,
who does not do snooze.
"""

import os

ENTRY = "After six years of faithful mornings, I resign, effective Friday. The rooster next door has agreed to cover my shift. He does not do snooze."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Gate assertions: 1-199 chars, a single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Read back and confirm the file on disk is exactly the gated entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt on disk differs from ENTRY"


if __name__ == "__main__":
    main()
