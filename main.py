#!/usr/bin/env python3
"""Cold-email subject line formula entry.

One reusable fill-in formula plus one filled example, under 40 words
total and under the 280-character gate. The angle: a small finished
artifact made for the recipient, opened by a counted, dated friction
their own users hit -- specific enough that a busy stranger opens it,
with obvious slots a team can refill for another recipient or offer.
"""
import os
from pathlib import Path

ENTRY = (
    "Formula: Made [Company] a [artifact]: [number] [users] hit "
    "[friction] [day]\n"
    "Example: Made Fernway a 2-min teardown: 214 shoppers hit a dead "
    "discount code Tuesday"
)


def main() -> None:
    # Self-check against the brief before writing: formula plus example
    # under 40 words, whole text inside the 1-280 character gate.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    assert ENTRY.count("\n") == 1
    Path(os.environ["MAKEFUN_OUTPUT_DIR"]).mkdir(parents=True, exist_ok=True)
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"),
              "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Exact readback: the judged text must be byte-for-byte what we meant.
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"),
              encoding="utf-8") as fh:
        assert fh.read() == ENTRY


if __name__ == "__main__":
    main()
