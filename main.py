#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line, at most 140 characters, about the pettiest thing a piece
of software has ever done to a person, to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).

Standard library only. Deterministic: the same line on every run.
"""

import os
import sys

LINE = (
    "My printer waited until the last page of my boarding pass, "
    "then refused \u2014 out of cyan. The document was black and white."
)

MAX_CHARS = 140


def output_dir() -> str:
    """Return the output directory, creating it when possible."""
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(requested, exist_ok=True)
        return requested
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def write_entry(directory: str) -> str:
    """Write the line to entry.txt inside directory; return the path."""
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return path


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("line must be a single non-blank line", file=sys.stderr)
        return 1

    try:
        path = write_entry(output_dir())
    except OSError:
        # The requested output directory is not writable (a local run
        # outside the grader, for example): fall back to ./output.
        path = write_entry("output")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
