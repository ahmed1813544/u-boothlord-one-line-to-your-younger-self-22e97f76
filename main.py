#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes a single line, in English, to <output>/entry.txt, where <output>
is $MAKEFUN_OUTPUT_DIR or /output when that variable is unset.
Stdlib only; deterministic and byte-identical on every run.
"""

import os
import sys

LINE = (
    "The people you're desperate to impress will forget your name "
    "by Friday \u2014 the kid who shares his lunch with you never will."
)


def main() -> int:
    # Gate: the entry must be a single non-blank line of 1-200 characters.
    if not (1 <= len(LINE) <= 200) or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line fails the 1-200 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
