#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one line: the funniest single excuse for arriving late, in one
sentence under 140 characters, to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my GPS took the scenic route, which turned out "
    "to be a road with no name and one very calm cow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
