"""The Friday Ship Lie-Off — make.fun entry.

Writes one line to /output/entry.txt: the most convincing lie a developer
tells themselves right before shipping on a Friday.
"""

import os

LIE = "Nobody deploys on Fridays except us, and that's exactly why nobody will notice if it breaks."

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the entry line, validated against the gate (1-140 chars)."""
    line = LIE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, must be 1-140")
    return line


def main() -> None:
    line = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read it back and confirm the gate sees exactly one clean line.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    assert written == line + "\n", "entry.txt does not match the entry line"
    print(f"wrote {len(line)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
