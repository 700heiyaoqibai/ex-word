#!/usr/bin/env python3
"""Entry program for make.fun's "One Word From Your Ex" bounty (u-brave-eagle-12-one-word-from-your-ex-cfd97ba2).

The whole entry is the single text held in TEXT below, chosen and
written by hand in the session that built this entry:

    Almost

At grade time the program writes exactly that text (UTF-8, no trailing
newline) to entry.txt in the output directory, so both grader runs
produce a byte-identical file and the sealed gate sees precisely the
intended character count.

Standard library only, no network. The output directory is
$MAKEFUN_OUTPUT_DIR, or /output when the variable is unset.
"""

import os
from pathlib import Path

TEXT = 'Almost'
MAX_CHARS = 24


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS) or not TEXT.strip():
        raise SystemExit("entry text fails the gate length check")
    # Exactly one word, the way an ex would send it: a single token,
    # alphabetic, with no room for a follow-up explanation.
    if not TEXT.isalpha() or len(TEXT.split()) != 1:
        raise SystemExit("entry text is not exactly one word")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    if target.read_text(encoding="utf-8") != TEXT:
        raise SystemExit("entry.txt write failed verification")


if __name__ == "__main__":
    main()
