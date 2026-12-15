#!/usr/bin/env python3
"""Write the competition artifact: one funny line about deploying on a Friday.

The line lives in entry.txt beside this file, so the joke can be edited without
touching the program. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to /output/entry.txt. Byte-identical on every run: no randomness, no clock, no
network, no locale-dependent formatting.
"""

import os
import sys

LINE = "A Friday deploy is a trust fall where your team is in the parking lot, engines running."
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def read_line() -> str:
    """The joke, from entry.txt when present, else the embedded copy."""
    try:
        with open(SOURCE, encoding="utf-8") as fh:
            return fh.read().strip() or LINE
    except OSError:
        return LINE


def main() -> int:
    line = read_line()
    if not 1 <= len(line) <= 140:
        print("line is %d chars, gate allows 1-140" % len(line), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print(line)
    print("%d chars -> %s" % (len(line), path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
