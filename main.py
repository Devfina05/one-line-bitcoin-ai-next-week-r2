#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy sentence predicting what Bitcoin and AI agents do
next week to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The line is fixed and deterministic: no randomness, no network, no clock,
no environment input beyond the output directory, so two runs always
produce byte-identical output. Standard library only.
"""

import os
import sys

# The entry: one sentence, 184 characters. Bold on purpose -- a specific
# price call ($50,000) and a specific price tag ($99/month) rather than a
# vague mood -- with a deadpan twist: the agents that scared Bitcoin with
# an encryption-cracking party trick pivot to selling protection from
# themselves. That is the joke, and it is also the prediction.
SENTENCE = (
    "Next week Bitcoin claws back over $50,000 while the AI agents that "
    "scared it there with their encryption-cracking party trick start "
    "charging $99 a month to protect you from themselves."
)

# Gate from the competition rules: entry.txt must be UTF-8 text of 1 to
# 280 characters, not only whitespace, and a single sentence.
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Fail loudly instead of shipping an entry the gate would refuse."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # Exactly one sentence: one terminal period, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(SENTENCE)
    if "--verify" in sys.argv[1:]:
        # Revision pass: verify-only mode. Prints the sentence and its
        # length to stdout without writing entry.txt, so the entry can be
        # checked without touching the output directory.
        print(SENTENCE)
        print(f"chars: {len(SENTENCE)}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Newline-terminated, UTF-8, no trailing spaces: the gate counts
    # characters, so the file content is the sentence plus one newline.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
