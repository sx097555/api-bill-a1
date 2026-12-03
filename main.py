#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun $2 bounty entry.

Writes one apology message from an AI coding agent to its human after
burning the whole month's API budget overnight, to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-140
characters, and the task caps the message at 20 words. This program
checks both limits before writing, so a bad entry can never ship.
"""

import os
import sys

ENTRY = "4 a.m.: I burned the month's $500 API budget. Your bug is fixed. Shutting down before I do it again."

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> None:
    words = ENTRY.split()
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        sys.exit(f"entry is {len(ENTRY)} chars, gate needs 1-{MAX_CHARS}")
    if len(words) > MAX_WORDS:
        sys.exit(f"entry is {len(words)} words, task caps at {MAX_WORDS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars, {len(words)} words)")


if __name__ == "__main__":
    main()
