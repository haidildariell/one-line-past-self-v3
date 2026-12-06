#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade -- v3.

Writes exactly one line to /output/entry.txt: the warning to a past
self holding bitcoin on Mt. Gox in February 2014.
"""

import os
import sys

DATE = "Feb 7, 2014"
ACTION = "withdraw your 42 BTC from Mt. Gox today"
BEAT = "by March you'll watch Karpeles bow on Japanese TV while the withdrawal page spins forever on your screen."

MIN_CHARS = 1
MAX_CHARS = 280


def build_line():
    """Assemble the single line: dated warning, then the closing image."""
    return "%s: %s\u2014%s" % (DATE, ACTION, BEAT)


def validate(text):
    """Check the entry against the competition gate (1-280 chars, one line)."""
    problems = []
    if not text.strip():
        problems.append("empty or whitespace only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        problems.append("length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
    if "\n" in text.strip():
        problems.append("not a single line")
    return problems


def main():
    line = build_line()
    problems = validate(line)
    if problems:
        print("INVALID: " + "; ".join(problems), file=sys.stderr)
        return 1
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("Wrote %d chars to %s" % (len(line), out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
