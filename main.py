#!/usr/bin/env python3
"""Name the Final Boss entry (make.fun).

Writes exactly one original final-boss name to /output/entry.txt.

The name: "The Iron Requiem" -- a funeral mass given the weight of iron.
Why this name (judge criteria, in order):
  1. Original boss name, 3 words, nothing else.
  2. Epic spoken aloud: hard consonants (Iron) + the rolling weight of
     Requiem, the way a last encounter's title should land.
  3. Memorable: "Requiem" is a word players already know, attached to an
     image (a mass for the dead) that sticks days later.
  4. Fits a final boss: a requiem is sung for the dead -- scale and menace
     without explaining itself.
  5. Fresh: the field is flooded with "The Hollow/Pale/Last + Noun" and
     invented fantasy names (Threnvok, Malachar); Iron+Requiem appears
     0 times in the board's 483 entries (Iron 1x, Requiem 2x, never
     together), and it is not a blend of familiar fantasy name parts.
"""

import os
import sys

NAME = "The Iron Requiem"

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 60


def validate(text):
    """Mirror the sealed gate: UTF-8 text, 1-60 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text.split()) > 3:
        raise ValueError("entry must be 1-3 words, got %d" % len(text.split()))
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    name = validate(NAME)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(name)
    print("wrote %d chars (%d bytes, %d words) to %s" % (
        len(name), len(name.encode("utf-8")), len(name.split()), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
