#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth -- make.fun program/v1 entry.

Writes one line, in the voice of the Moon reviewing Earth after watching
it for four billion years, to /output/entry.txt.

The line is built on the three things the brief says the Moon would
actually notice: the tides it pulls, the lights it watches blink on, and
the one species that finally started staring back -- and on the sting in
that staring back: humanity's thank-you was footprints, a flag planted in
the Moon's face, and calling it a giant leap. The closing phrase quotes
humanity's own boast back at it, which is what makes the line quotable
rather than merely pretty.
"""

import os

LINE = (
    "Four billion years I tugged your tides, and when you finally looked "
    "back, you planted a flag in my face and called it a giant leap."
)


def main() -> None:
    # The gate admits 1 to 140 characters; fail loudly rather than
    # submitting an entry the scorer would refuse.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    # Exactly the line, no trailing newline: the gate counts characters.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
