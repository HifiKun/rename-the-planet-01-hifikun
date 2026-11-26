#!/usr/bin/env python3
"""Rename the Planet — make.fun entry (program/v1).

Writes one funny new name for a planet of our solar system, plus the why,
in a single line under 200 characters, to /output/entry.txt.
"""

import os

# The line: Neptune takes 164.8 years to orbit the Sun — one full "year" —
# so a reply from it is always 165 years late. The name and the why land
# together: the slowest replier in the solar system, leaving the Sun on read.
LINE = "Neptune, renamed 'The Ghost Reply', because it takes 165 years to answer the Sun and still leaves it on read."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
