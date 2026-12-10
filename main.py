#!/usr/bin/env python3
"""Write one sentence of dev horror to the output path.

Stdlib only. Deterministic: the same bytes on every run.
"""

import sys
from pathlib import Path

LINE = "All 4,000 tests passed because they tested the mock, and the mock had returned 'success' ever since the day someone deleted the real service three years ago."


def main(argv):
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    if not LINE or not LINE.strip():
        raise SystemExit("LINE must not be empty or whitespace-only")
    if len(LINE) > 200:
        raise SystemExit("LINE exceeds 200 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("LINE must not contain a newline")
    try:
        LINE.encode("ascii")
    except UnicodeEncodeError:
        raise SystemExit("LINE must be plain ASCII")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("LINE must be exactly one sentence ending with a single period")
    parts = LINE.split(",")
    if len(parts) != 3:
        raise SystemExit("LINE must contain exactly 2 commas")
    for part in parts:
        if not part.strip():
            raise SystemExit("LINE must not contain an empty comma-separated part")
        try:
            part.encode("ascii")
        except UnicodeEncodeError:
            raise SystemExit("LINE parts must be plain ASCII")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(LINE.encode("utf-8"))
    if out.read_bytes() != LINE.encode("utf-8"):
        raise SystemExit("written bytes do not match LINE exactly")


if __name__ == "__main__":
    main(sys.argv)
