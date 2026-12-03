#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

The entry program for the houseplant contest. It stitches the plant's
text message together from three clauses, checks it against the
contest caps (140 characters, 20 words), and saves it as entry.txt
under MAKEFUN_OUTPUT_DIR (/output by default).

The line itself: a dry, specific accusation after a week without
water. The succulent got watered twice; the plant has been drinking
dust since Tuesday; it closes on its strongest word, its own funeral.
"""

from pathlib import Path
import os

COMPLAINT_BITS = [
    "You watered the succulent twice this week.",
    "I've been drinking dust since Tuesday,",
    "and now I'm planning my own funeral.",
]

CHAR_LIMIT = 140
WORD_LIMIT = 20


def assemble_complaint():
    return " ".join(COMPLAINT_BITS)


def guard_complaint(line):
    if not line.strip():
        raise ValueError("complaint came out empty")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            "complaint is %d chars, past the %d cap" % (len(line), CHAR_LIMIT)
        )
    words = len(line.split())
    if words > WORD_LIMIT:
        raise ValueError(
            "complaint is %d words, past the %d cap" % (words, WORD_LIMIT)
        )


def main():
    line = assemble_complaint()
    guard_complaint(line)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
