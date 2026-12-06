#!/usr/bin/env python3
"""Entry for the make.fun bounty "Last Slice, One Line".

The whole entry is one line, spoken by the last slice of pizza in the box
that nobody took. This program writes that line to /output/entry.txt as
UTF-8 text with no trailing newline, then reads the bytes back and checks
them against the bounty's gate: 1 to 140 characters, one line, not only
whitespace.

It is deterministic: the line is a constant, there is no randomness, no
clock, no network, and nothing is read from the environment.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140

# The line. Setup, then the turn, then the punch.
ENTRY = (
    "Somebody wrote MINE on my lid in Sharpie at 9:41 and shut it. "
    "The plastic table just proposed; I said yes, because nobody else was asking."
)


def check_line(text):
    """Fail loudly (non-zero exit) if the line would break the gate."""
    if not isinstance(text, str):
        sys.exit("ERROR: the entry must be a string")
    if "\n" in text or "\r" in text:
        sys.exit("ERROR: the entry must be a single line (no line breaks)")
    if text != text.strip():
        sys.exit("ERROR: the entry must not start or end with whitespace")
    if not text.strip():
        sys.exit("ERROR: the entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit(
            "ERROR: the entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            sys.exit("ERROR: the entry must not contain control characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("ERROR: the entry is not encodable as UTF-8")


def write_entry(text):
    """Write the line to /output/entry.txt, exactly those bytes and nothing else."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" disables newline translation; nothing appends a line break.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def verify_written(text):
    """Read back the bytes that actually landed and hold them to the gate too."""
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    written = raw.decode("utf-8")
    if written != text:
        sys.exit("ERROR: read-back mismatch")
    if b"\n" in raw or b"\r" in raw:
        sys.exit("ERROR: the file contains a line break")
    if not written.strip():
        sys.exit("ERROR: the file is only whitespace")
    if not MIN_CHARS <= len(written) <= MAX_CHARS:
        sys.exit("ERROR: the read-back length is out of range")
    return written


def main():
    check_line(ENTRY)
    write_entry(ENTRY)
    written = verify_written(ENTRY)
    print("chars: %d" % len(written))
    print("bytes: %d" % len(written.encode("utf-8")))
    print("text: %s" % written)


if __name__ == "__main__":
    main()
