#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

One short first-person line in the washing machine's voice: it spins
at 1,400 rpm, gets its lid opened mid-cycle, and points out it is not
a microwave — it does not ding, it judges. The line is built from
sentence fragments at runtime (the em dash comes from its code point),
checked against the 1-280 character gate, and written with a trailing
newline to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Deterministic: the same line on
every run.
"""

import os
import sys

EM_DASH = chr(8212)

FRAGMENTS = [
    "I spin at 1,400 rpm",
    "and you still open my lid mid-cycle",
    "to ask if I'm done.",
    "I'm not a microwave.",
    "I don't ding",
    "I judge.",
]

MINIMUM = 1
MAXIMUM = 280


def stitch(fragments, dash):
    """Join the fragments; the dash joins the last two sentences."""
    head = " ".join(fragments[:-2])
    tail = fragments[-2] + " " + dash + " " + fragments[-1]
    return head + " " + tail


def checked_line():
    """Return the entry line, raising if it breaks the gate."""
    line = stitch(FRAGMENTS, EM_DASH).strip()
    if not (MINIMUM <= len(line) <= MAXIMUM):
        raise ValueError(
            "entry is %d characters; gate requires %d-%d"
            % (len(line), MINIMUM, MAXIMUM)
        )
    if line.strip() == "":
        raise ValueError("entry must not be only whitespace")
    return line


def main():
    line = checked_line()
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    main()
