#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one original funny one-line horoscope for a programmer to
/output/entry.txt. Standard library only, deterministic: the same bytes
on every run. An optional first argument overrides the output path (for
local checks); with no argument the entry is written to /output/entry.txt.
"""

import os
import sys

LINE = "This week your PR will be approved in four minutes by someone who didn't read it, and your deploy will break production on the one line you were sure about."


def main() -> None:
    # Gate-guard: the sealed scorer requires UTF-8 text of 1-159
    # characters, not only white space, on a single line. Validate the
    # exact bytes that will be written, before writing them.
    encoded = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 159:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-159")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-blank line")
    if encoded.decode("utf-8") != LINE:
        raise ValueError("line is not round-trip UTF-8")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
