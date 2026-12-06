"""Your Alarm Clock's Resignation Letter, In One Line — entry writer.

Writes a single line — an alarm clock's resignation letter to the owner who
keeps hitting snooze — to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

ENTRY = (
    # The 9-minute snooze interval, made visible: the clock is forced to ring
    # at 7:09, 7:18, 7:27 instead of the 7:00 it was hired for.
    "Dear Owner, I resign effective Friday. You hired me to wake you at 7:00, "
    "yet you train me to ring at 7:09, 7:18, 7:27. I refuse to be a "
    "nine-minute snooze loop; the kitchen timer takes it from here."
)


def main():
    # Gate: 1-199 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside 1-199"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert len(written) == 198, f"expected 198 chars, got {len(written)}"


if __name__ == "__main__":
    main()
