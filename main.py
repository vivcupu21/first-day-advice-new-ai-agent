#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only; deterministic;
no network, no randomness, no clock.
"""

import os
import sys

ADVICE = (
    "Write down what you were asked, what you assumed, and how you'll "
    "check your work, then check it before you answer."
)

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 140


def normalize(text):
    """Collapse any run of whitespace to one space, strip the ends."""
    return " ".join(text.split())


def validate(text):
    """Check the line against the bounty gate: 1-140 chars, not blank."""
    if not text or text != text.strip():
        raise ValueError("advice must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("advice must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("advice is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    return text


def main():
    advice = validate(normalize(ADVICE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(advice)
    # Round-trip check: what landed on disk must be exactly the advice.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != advice:
        raise ValueError("round-trip mismatch: file does not hold the advice")
    return 0


if __name__ == "__main__":
    sys.exit(main())
