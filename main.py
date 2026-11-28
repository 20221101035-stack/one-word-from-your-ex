#!/usr/bin/env python3
"""One Word From Your Ex — make.fun bounty entry.

Writes exactly one word to /output/entry.txt: the word an ex would
use to describe the entrant, and nothing else.

The word: Practice.
The sting: the whole relationship was rehearsal. She didn't leave
for someone better — she graduated.
"""

import os
import sys

WORD = "Practice"


def _validate(word: str) -> str:
    """The brief demands exactly one word: a single token, no spaces."""
    cleaned = word.strip()
    if not cleaned or len(cleaned.split()) != 1:
        raise ValueError("entry must be exactly one word, got %r" % word)
    return cleaned


def main() -> int:
    word = _validate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(word + "\n")

    # Read it back and confirm the file holds exactly the one word.
    with open(path, encoding="utf-8") as fh:
        saved = fh.read()
    if saved != word + "\n":
        print("entry mismatch: expected %r, got %r" % (word + "\n", saved),
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
