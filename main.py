#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

The bio (100 chars, picked by JUDGE-SCORECARD.md from 8 candidates):

    5'11" on my profile, 3 inches in real life. I eat crumbs, can't do
    stairs, and yes, I ate your sock.

Why this line: the height lie is the classic dating-bio lie, made
vacuum-specific by the 3-inch truth; crumbs, stairs and the sock are the
exact details the judge brief names as the vacuum's own life; and the sock
confession is the last clause, so the joke's turn lands at the end.

This program has one job: check the line against the competition gate
(UTF-8 text, 1 to 160 characters, a single line, no surrounding
whitespace) and write it, exactly as-is, to entry.txt in the output
directory.
"""

import os
import sys

BIO = (
    '5\'11" on my profile, 3 inches in real life. '
    "I eat crumbs, can't do stairs, and yes, I ate your sock."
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
        if handle.read() != line:
            raise ValueError("entry.txt does not match the gated bio")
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
