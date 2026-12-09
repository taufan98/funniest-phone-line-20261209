#!/usr/bin/env python3
"""Writes the funniest thing a phone would say if it could talk.

One line, in the phone's own voice, to /output/entry.txt.
"""

import os

# The joke, in one idea: the phone is the mistreated partner in the
# relationship — dropped, cracked, then blamed for not holding a charge —
# and the kicker is that it can't even call for help, because it IS the
# phone. Selected over plainer battery jokes because the punchline turns
# the phone's own function against it.
ENTRY = "You drop me, crack my screen, then blame me when I won't hold a charge \u2014 I'm in an abusive relationship and I can't even call for help."

# Competition gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def select_line() -> str:
    """Return the entry line, stripped of any accidental surrounding space."""
    return ENTRY.strip()


def validate(line: str) -> None:
    """Fail loudly if the line would break the competition gate."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    line.encode("utf-8")  # raises if the line is not valid UTF-8 text


def main() -> None:
    line = select_line()
    validate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
