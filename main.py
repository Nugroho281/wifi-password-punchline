#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry generator.

Writes the winning one-liner (variant V2 "Guest124") to /output/entry.txt.
Pure Python stdlib, deterministic, no network access.

The joke: a household's yearly "security ritual" is incrementing the
guest Wi-Fi password by one digit — the password itself is the punchline.
Gate: the entry must be 1-140 characters, exactly one line.
"""

import os

ENTRY = "Our guest Wi-Fi password is 'guest123'. We change it every year, to 'guest124'."

MAX_LENGTH = 140


def main():
    if not 1 <= len(ENTRY) <= MAX_LENGTH or "\n" in ENTRY:
        raise ValueError(
            "Entry violates the gate: must be 1-%d characters, exactly one line "
            "(got %d characters)." % (MAX_LENGTH, len(ENTRY))
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
