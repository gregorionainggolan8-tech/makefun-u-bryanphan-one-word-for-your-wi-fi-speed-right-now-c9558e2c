#!/usr/bin/env python3
"""Write the one-word Wi-Fi speed entry to the output directory."""

import os

WORD = "Prehistoric"
NOTE = "A carrier pigeon just lapped it."
ENTRY = f"{WORD}. {NOTE}"


def validate(entry: str) -> None:
    """Guard the contest limits: one word, short note, 180 chars total."""
    if not 1 <= len(entry) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if len(NOTE) > 100 or len(NOTE.split()) > 8:
        raise ValueError("note must be at most 8 words and 100 characters")
    if " " in WORD:
        raise ValueError("the speed word must be a single word")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
