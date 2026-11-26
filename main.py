#!/usr/bin/env python3
"""Write one sentence: the apology an AI agent owes you.

Deterministic, stdlib only, no network. Writes the sentence to
entry.txt in MAKEFUN_OUTPUT_DIR (or /output if unset) and prints it.
"""

import os
import sys

SENTENCE = (
    "I'm sorry I was so confident about the wrong answer "
    "that I made you doubt the one you already had right."
)

TERMINATORS = (".", "!", "?")


def validate(sentence: str) -> None:
    """Enforce the competition's hard limits before writing."""
    if not sentence or not sentence.strip():
        raise ValueError("sentence must not be empty or only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if not 1 <= len(sentence) <= 200:
        raise ValueError(
            f"sentence must be 1-200 Unicode code points, got {len(sentence)}"
        )
    # Exactly one sentence: one terminator, at the very end, none inside.
    terminator_count = sum(sentence.count(t) for t in TERMINATORS)
    if terminator_count != 1:
        raise ValueError(
            f"sentence must contain exactly one terminator, got {terminator_count}"
        )
    if sentence[-1] not in TERMINATORS:
        raise ValueError("sentence must end with a terminator")


def main() -> int:
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
