#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single sales pitch line (1-199 characters) to entry.txt in the
output directory. Pure Python standard library only.
"""

import os
import sys

# The pitch: the penguin's current berg is rented, crowded and melting.
# Ours is oceanfront, comes with a deed, has silent neighbours, and turns
# the penguin's waddle into a strut - with a scarcity twist at the end:
# a named rival penguin is already circling the last one. Setup, then
# two sharp turns, and no snow, cold or fish joke in sight.
LINE = (
    "Sir, your current berg is rented, crowded, and melting. "
    "This one is oceanfront, deed included, neighbours silent - "
    "and it turns your waddle into a strut. "
    "Only one left, and Kevin is circling it."
)

MAX_CHARS = 199


def main() -> int:
    if len(LINE) < 1 or len(LINE) > MAX_CHARS:
        print(
            f"Refusing to write: line is {len(LINE)} chars, "
            f"gate requires 1-{MAX_CHARS}.",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("Refusing to write: line is only whitespace.", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("Refusing to write: entry must be a single line.", file=sys.stderr)
        return 1

    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

    # Read back and verify: exact content, char count, single line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("Verification failed: written content differs.", file=sys.stderr)
        return 1
    print(f"Wrote {len(LINE)}-char line to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
