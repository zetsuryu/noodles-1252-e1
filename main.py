#!/usr/bin/env python3
"""Entry for the make.fun bounty: Your Instant Noodles' One-Line Yelp Review
of Your Life Choices.

Writes one Yelp-style line, in the voice of a single pack of instant
noodles, to /output/entry.txt as UTF-8 with no trailing newline.
"""

import os
import sys

LINE = (
    "Two stars: I'm the rebound he chose after deleting a 2:07 a.m. "
    "'u up?' to his ex — and I still said yes faster than she ever did."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    data = LINE.encode("utf-8")
    if data.decode("utf-8") != LINE:
        raise ValueError("entry must round-trip as UTF-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
