#!/usr/bin/env python3
"""Write this entry's office one-liner to the competition output directory.

The joke lives in entry.txt next to this script, so there is one copy of the
text and nothing to drift. Reading a fixed file and writing it back makes the
run deterministic: identical bytes land in $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt) every time.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def read_joke() -> str:
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = read_joke()
    # Gate: UTF-8, 1..280 characters, not only white space. Stripping above
    # means a non-empty text is also non-blank.
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry.txt is {len(text)} characters, need 1..280")

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
