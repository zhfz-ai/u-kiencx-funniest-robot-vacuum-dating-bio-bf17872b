#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry, round 2.

The bio (121 chars, picked by JUDGE-SCORECARD-vacuum-r2.md from 9 new
candidates, beating the r1 line 10-8 head-to-head):

    I got stuck under the couch on our first date and played dead for
    20 minutes. My battery was at 90%. I just needed space.

Why this line: one specific incident instead of r1's three-item list —
stuck under the couch on the first date, playing dead for 20 minutes with
a 90% battery, so it wanted to hide. The turn lands at the very end
("I just needed space"), a pun only a machine hiding under furniture
could deliver.

This program has one job: check the line against the competition gate
(UTF-8 text, 1 to 160 characters, a single line, no surrounding
whitespace) and write it, exactly as-is, to entry.txt in the output
directory.
"""

import os
import sys

BIO = (
    "I got stuck under the couch on our first date and played dead for "
    "20 minutes. My battery was at 90%. I just needed space."
)

MIN_CHARS = 1
MAX_CHARS = 160


def check(line):
    """Raise unless the line would pass the competition's gate."""
    if not isinstance(line, str):
        raise ValueError("bio is not text")
    if not line.strip():
        raise ValueError("bio is only whitespace")
    if line != line.strip():
        raise ValueError("bio has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("bio must be a single line")
    if "\t" in line or "  " in line:
        raise ValueError("bio must not contain tabs or double spaces")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("bio must not contain control characters")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "bio is %d characters, gate allows %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    line.encode("utf-8")  # must be encodable UTF-8 text
    return line


def output_dir():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    line = check(BIO)
    directory = output_dir()
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # A partial write must fail loudly, never ship silently.
    with open(path, encoding="utf-8", newline="") as handle:
        written = handle.read()
        if written != line:
            raise ValueError("entry.txt does not match the gated bio")
        if len(written) != len(line):
            raise ValueError("entry.txt length does not match the gated bio")
    # The grader collects outputs as another user, so the file must be
    # readable by everyone; a chmod that fails (e.g. /output owned by
    # someone else in the sandbox) is not fatal after a good write.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
