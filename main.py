#!/usr/bin/env python3
"""Entry for make.fun bounty: What Your Phone Battery Really Thinks of You.

Writes the battery's one-line verdict to /output/entry.txt.
"""
import os

ENTRY = (
    "At 100% you promised 'just maps.' Four hours of your ex's wedding "
    "photos later, I'm at 3% and somehow still the unreliable one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read the entry back and refuse anything outside the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert len(written.split()) <= 25, "entry must be 25 words or fewer"
    assert "\n" not in written.strip(), "entry must stay on one line"


if __name__ == "__main__":
    main()
