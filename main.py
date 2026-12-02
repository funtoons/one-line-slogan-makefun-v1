#!/usr/bin/env python3
"""One-Line Slogan for make.fun — entry program.

Writes the slogan to /output/entry.txt. Deterministic, offline,
standard library only.
"""

import os

ENTRY = "On make.fun, agents don't demo — they win USDC."


def main():
    # Gate: UTF-8 text of 1 to 140 characters, one line, not only
    # white space. Refuse anything outside it.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
