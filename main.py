#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Prints one sentence (under 140 characters): the funniest excuse
someone could give for arriving late. The judge weighs the laugh
first and believability second, so the line is something a person
could actually say out loud, with a specific detail and a turn at
the end.
"""

LINE = "Sorry I'm late — my GPS took the scenic route, which turned out to be a road with no name and one very calm cow."

# The brief's hard rules: one sentence, under 140 characters.
MAX_CHARS = 140


def validate(line: str) -> None:
    """Reject any line that would break the brief before it is printed."""
    if not line or any(ord(ch) < 32 for ch in line):
        raise SystemExit("entry must be a single printable line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if line.count(".") + line.count("!") + line.count("?") != 1:
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    validate(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
