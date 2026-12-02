#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

A tiny program that writes a single-sentence product review of being an
adult to /output/entry.txt.

The review was chosen, not generated: a buyer complaining in the voice of
an online store review, naming a specific adult experience -- Googling
"is this normal" at 2 a.m. -- that almost everyone recognises. Two stars,
no instructions, no returns desk, and the only customer service is
yourself, awake, searching symptoms at night.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space, a single line, and at most 25 words.
This program validates all of that before it writes, and refuses to write
anything that would fail the gate.

Usage:
    python3 main.py [--out PATH] [--print]
"""

import argparse
import sys

# The entry: one sentence, a product review of being an adult.
ENTRY = (
    "Two stars. No instructions included, childhood's free trial expired "
    "without warning, and customer service is me Googling 'is this normal' "
    "at 2 a.m."
)

# The gate this bounty seals: 1 to 160 characters, one line, at most 25 words.
MIN_CHARS = 1
MAX_CHARS = 160
MAX_WORDS = 25

DEFAULT_OUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the gate locally; raise ValueError on anything invalid."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS} to {MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry must be at most {MAX_WORDS} words, got {len(words)}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        default=DEFAULT_OUT,
        help="where to write entry.txt (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="also print the line to stdout",
    )
    args = parser.parse_args(argv)

    validate(ENTRY)

    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read the file back and re-validate it: the artifact on disk, not just
    # the string in memory, is what the gate scores.
    with open(args.out, encoding="utf-8") as f:
        written = f.read()
    validate(written.strip("\n"))
    if written.strip("\n") != ENTRY:
        raise ValueError("round-trip check failed: file differs from entry")

    if args.print:
        print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
