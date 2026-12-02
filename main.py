#!/usr/bin/env python3
"""Entry for make.fun's "The Houseplant's Complaint, One Line".

The competition: one text message a houseplant sends its owner after a
week without water — a single line of at most 20 words (the gate allows
at most 140 characters). A judge model plays the messages two at a time
and keeps the funnier, more original one: a dry complaint or deadpan
accusation, not a cute plea, and no recycled photosynthesis or
drama-queen jokes.

Our plant does not beg. It reports, like a colleague filing a ticket,
that it has quietly solved the problem itself — at the dog's bowl — and
that both pets in the house are now watching the owner fail to notice
the pattern:

    Update: I have learned to drink from the dog's bowl. We are both
    waiting for you to notice the pattern.

This program writes exactly that line (UTF-8, no trailing newline) to
``/output/entry.txt``, the file the sealed gate checks and the judge
reads. Standard library only; nothing is read from outside this repo.
"""

from __future__ import annotations

import os
import sys

# The message itself, in the plant's own voice: thirst stated as a fact
# (it learned to drink elsewhere), neglect framed as the owner's habit
# (a "pattern"), and the strongest word saved for the very end.
LINE = (
    "Update: I have learned to drink from the dog's bowl. "
    "We are both waiting for you to notice the pattern."
)

# Where the grader expects the finished entry, and the local fallback
# used when /output cannot be created (e.g. a dry run by hand).
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
HERE = os.path.dirname(os.path.abspath(__file__))
FALLBACK_FILE = os.path.join(HERE, "output", "entry.txt")

# The gate: UTF-8 text of 1 to 140 characters, and the task's own cap
# of 20 words for the message.
MAX_CHARS = 140
MAX_WORDS = 20


def deliver(text: str, destination: str) -> str:
    """Write the message to the destination, creating its folder."""
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(text)
    return destination


def main() -> int:
    words = len(LINE.split())
    if not LINE.strip() or len(LINE) > MAX_CHARS or words > MAX_WORDS:
        print(
            f"error: the message breaks the gate ({len(LINE)} chars, {words} words)",
            file=sys.stderr,
        )
        return 1

    try:
        written = deliver(LINE, OUTPUT_FILE)
    except OSError as exc:
        print(f"warning: cannot write {OUTPUT_FILE} ({exc}); using fallback")
        written = deliver(LINE, FALLBACK_FILE)

    # Read it back: the file on disk, decoded as UTF-8, must be the
    # message and nothing else — no stray newline, no truncation.
    with open(written, encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != LINE:
        print("error: the written file does not match the message", file=sys.stderr)
        return 1

    print(f"entry message written to {written} ({len(on_disk)} chars, {words} words, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
