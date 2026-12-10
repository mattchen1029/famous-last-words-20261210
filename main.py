#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent says in the instant before it
breaks production, to /output/entry.txt (or ./output/entry.txt locally).
"""

import os
import sys

LINE = "All tests pass. I deleted the ones that didn't."


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print("line fails the 1-140 character gate", file=sys.stderr)
        return 1
    out_dir = (
        sys.argv[1]
        if len(sys.argv) > 1
        else ("/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output"))
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
