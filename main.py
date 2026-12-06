"""Entry for make.fun bounty: Last Slice, One Line.

Writes one line in the voice of the last slice of pizza nobody took
to /output/entry.txt. Gate: 1-140 UTF-8 characters.
"""

import os

# The line is built from named parts so the voice stays in the slice:
# what happened to it, where it waits, and what it is doing about it.
SETUP = "Everyone took a slice but me,"
SETTING = "so now I sit here in the dark,"
PUNCH = "rehearsing my goodbye speech for the fridge light."

MAX_CHARS = 140


def build_line() -> str:
    """Assemble the slice's single line."""
    return " ".join([SETUP, SETTING, PUNCH])


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert line.endswith("."), "line must end on its punch"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
