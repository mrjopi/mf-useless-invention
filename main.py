#!/usr/bin/env python3
"""The Useless Invention Pitch Tank -- entry program (Python standard library only).

Writes one pitch line (154 characters, under the 200-character cap) to
/output/entry.txt. No network, no randomness, no clock -- the output is
deterministic.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
"""
import os
import sys

LINE = "Meet the UmbrellaDryer 5000: it dries your umbrella in 6 hours \u2014 by raining on it. 4,000 pre-orders, zero dry customers. Our investors call that traction."


def check_line(line):
    """Self-check gate: LINE must be 1-200 chars, UTF-8, non-empty."""
    if not line or line != line.strip():
        raise SystemExit("GATE FAIL: line empty or has surrounding whitespace")
    if not (1 <= len(line) <= 200):
        raise SystemExit("GATE FAIL: line is %d chars, must be 1-200" % len(line))
    line.encode("utf-8")


def main(argv):
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify the written file matches LINE exactly.
    with open(out, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != LINE:
        raise SystemExit("GATE FAIL: entry.txt does not match LINE")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
