#!/usr/bin/env python3
"""Writes the funniest thing a phone would say if it could talk.

One line, in the phone's own voice, to /output/entry.txt.
"""

import os

ENTRY = "You drop me, crack my screen, then get mad when I won't hold a charge \u2014 I'm in an abusive relationship and I can't even call for help."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
