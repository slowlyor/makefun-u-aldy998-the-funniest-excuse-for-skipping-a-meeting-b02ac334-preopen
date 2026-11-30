#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Excuse for Skipping a Meeting.

Writes a single-line excuse to /output/entry.txt. Deterministic,
stdlib only, no network.
"""

import os

EXCUSE = (
    "Sorry, I have to skip the meeting \u2014 my Roomba escaped "
    "and I'm chasing it down the street in my socks."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text and not text.isspace()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Re-read and verify the gate on the file as written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "written entry does not match"
    assert 1 <= len(text) <= 140
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
