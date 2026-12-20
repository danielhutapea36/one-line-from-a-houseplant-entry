#!/usr/bin/env python3
"""One line spoken by a houseplant that has quietly given up.

Writes the line to /output/entry.txt (UTF-8, one line, 1-160 chars).
Standard library only, deterministic, no network, no secrets.
"""

import os

LINE = "You watered me once in March and called it love; now I'm the brown thing you dust around."
# The plant's voice: one remembered watering, the owner's self-flattery,
# and the resigned present tense — brown, dusty, still on the shelf.


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
