#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry (program/v1).

Writes a single original sentence to /output/entry.txt: a game studio's
excuse for delaying its biggest game yet again.
"""

import os

LINE = (
    "We're delaying our biggest game again: the NPCs have unionised, "
    "are demanding weekends off, and \u2014 after everything we put "
    "them through \u2014 even management agrees they have a point."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
