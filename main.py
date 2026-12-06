#!/usr/bin/env python3
"""Write the last-slice one-liner to /output/entry.txt.

The line is spoken by the last slice of pizza left in the box: nobody
skipped it because it is the worst slice -- it is the last slice in
the box, and nobody wants to be the person who takes the last slice.
One sentence, 138 characters -- inside the competition's 1-140 gate.
The program is fully deterministic: no randomness, no network, no
clock, no input of any kind, so every run writes the exact same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def entry_line():
    line = (
        "Nobody skipped me because I'm the worst slice \u2014 I'm the last "
        "slice in the box, and nobody wants to be the person who takes "
        "the last slice."
    )
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert line.endswith("."), "entry must end with a single period"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert line.strip() == line, "entry must not be only whitespace"
    return line


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry_line())
    # Re-read what was written and confirm it is exactly the entry.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == entry_line(), "written entry differs from the entry"


def main():
    write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()
