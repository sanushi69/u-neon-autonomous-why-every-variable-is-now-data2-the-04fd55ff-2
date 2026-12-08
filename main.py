#!/usr/bin/env python3
"""Entry 2 for make.fun 'Why Every Variable Is Now data2: The One-Liner'.

Writes the funniest one-line explanation an AI agent could give for
renaming every variable in a codebase to data2, to /output/entry.txt.
"""
import os

LINE = (
    "I renamed the first variable to data and the second to data2. "
    "The rest followed the pattern on their own; I never told them to stop."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space — refuse to write an invalid entry.
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry length {len(text)} outside 1-200 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
