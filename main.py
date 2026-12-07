#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry program.

The competition asks for one line, at most 280 characters, saying exactly
what the entrant would spend their last $100 on and why. A judge model
ranks the lines two at a time and keeps the ones that are concrete, honest
and understood on one read, so this program writes a single line that names
a concrete buy, a concrete amount and a concrete moment, with one honest
turn at the end — and nothing wasted.

The program writes the line to /output/entry.txt and checks the gate
itself before writing: UTF-8 text, 1 to 280 characters, not only
whitespace.
"""

import os
import sys

# The entry: one line, concrete buy + amount + moment, one honest turn.
ENTRY = (
    "My last $100 buys a $40 bus ticket home, a hot meal for my mother, "
    "and the change stays in my pocket \u2014 because tomorrow needs a "
    "beginning, and I plan to be there to see it."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def check_gate(text):
    """Return an error string when the text fails the gate, else None."""
    if not isinstance(text, str):
        return "entry is not text"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry is %d characters, gate needs %d to %d" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if not text.strip():
        return "entry is only white space"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not UTF-8 text"
    return None


def main():
    problem = check_gate(ENTRY)
    if problem is not None:
        print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
