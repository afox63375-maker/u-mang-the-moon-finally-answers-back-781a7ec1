#!/usr/bin/env python3
"""The Moon Finally Answers Back.

One line, spoken by the Moon itself, after four billion years of
listening to wishes, howls and late-night promises: it kept the
receipts, and nobody ever asked how it was doing.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt when set,
else /output/entry.txt, else ./entry.txt. Standard library only.
"""

import os

LINE = (
    "I heard every wish, every howl, every 2 a.m. promise \u2014 "
    "four billion years of it. Nobody ever asked how I was doing. "
    "I'm tired, I'm cratered, and I kept the receipts."
)


def main() -> None:
    # The gate requires 1 to 240 characters; refuse to write an
    # out-of-range line rather than submit an invalid entry.
    if not 1 <= len(LINE) <= 240:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-240")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
