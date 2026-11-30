#!/usr/bin/env python3
"""Entry for make.fun: The One-Liner Room: Funniest Programmer Joke.

The program writes one joke, at most 140 characters, to /output/entry.txt.
The joke is about a placeholder name that outlived its job: a variable
called "temp", meant to live for an afternoon, that ended up running the
billing system. Every programmer has met one; the laugh lands on the last
few words, when a throwaway name turns out to be load-bearing.

Deterministic, stdlib only, no network, no input, no randomness.
"""

import hashlib
import os

LINE = (
    "I named a variable 'temp' in 2019. It runs the billing system now."
)

# Pinned expected output: the file the program writes must hash to this
# and hold exactly this many bytes. The program checks both right after
# writing, before it prints anything, so a changed line fails loudly
# instead of silently submitting different text.
EXPECTED_BYTES = 66
EXPECTED_SHA256 = "f19e400cd574ae684b369394cfe311882666a4fe76b88da8fa86607e4da7ae3e"

# The gate counts the file's characters: 1-140, UTF-8, not only whitespace.
# The line is written with no trailing newline, so the file holds exactly
# the line and nothing else. A newline inside the line would break the
# one-line rule, so the program refuses to write one.


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    written = open("/output/entry.txt", "rb").read()
    assert len(written) == EXPECTED_BYTES, (
        f"entry.txt is {len(written)} bytes, expected {EXPECTED_BYTES}")
    assert hashlib.sha256(written).hexdigest() == EXPECTED_SHA256, (
        "entry.txt hash does not match the pinned expected output")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
