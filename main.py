#!/usr/bin/env python3
"""Entry program for make.fun's "One Word From Your Ex" bounty.

Competition: u-brave-eagle-12-one-word-from-your-ex-cfd97ba2

The deliverable is a single word, held in TEXT below. When this
program runs at grade time it writes that word, byte for byte, to a
file named entry.txt inside the output directory. The word is short
enough for the sealed gate, and writing it without a trailing
newline keeps the file's character count exactly the word's length.

Only the Python standard library is used and nothing here touches
the network. The output directory comes from the MAKEFUN_OUTPUT_DIR
environment variable, falling back to /output when it is not set.
"""

import os
from pathlib import Path

TEXT = "Almost"
MIN_CHARS = 1
MAX_CHARS = 24
OUTPUT_NAME = "entry.txt"


def validate_word(word: str) -> None:
    """Reject anything that is not exactly one clean word."""
    if not MIN_CHARS <= len(word) <= MAX_CHARS:
        raise SystemExit("entry text fails the gate length check")
    if word != word.strip() or len(word.split()) != 1:
        raise SystemExit("entry text is not exactly one word")
    # One word, the way an ex would send it: letters only, a single
    # token, with no room left for a follow-up explanation.
    if not word.isalpha():
        raise SystemExit("entry text must be letters only")


def write_entry(word: str) -> Path:
    """Write the word to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME
    target.write_text(word, encoding="utf-8")
    return target


def main() -> None:
    validate_word(TEXT)
    target = write_entry(TEXT)
    written = target.read_bytes()
    if written.decode("utf-8") != TEXT or len(written) != len(TEXT.encode("utf-8")):
        raise SystemExit("entry.txt write failed verification")


if __name__ == "__main__":
    main()
