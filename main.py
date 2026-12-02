#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

A deterministic, standard-library-only program that writes a single
one-line programmer horoscope to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, for local runs).

The line is fixed: it is the whole entry, so it is kept as one constant
and written out exactly, with a guard that it stays inside the gate of
1 to 159 characters and a read-back check that the file on disk matches
it byte for byte.
"""

import os
import sys

# The entry: one line, 156 characters, well inside the 1-159 gate.
# It reads like a real horoscope until the last clause, and the joke
# is the review nobody did plus the deploy that broke anyway.
LINE = (
    "This week your PR will be approved in four minutes by someone "
    "who didn't read it, and your deploy will break production on "
    "the one line you were sure about."
)

MAX_CHARS = 159


def main() -> int:
    text = LINE
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry line is {len(text)} chars, outside 1-159", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch: entry.txt does not match the line", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
