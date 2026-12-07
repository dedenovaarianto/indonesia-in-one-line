#!/usr/bin/env python3
"""Entry program for the make.fun "Indonesia in One Line" bounty.

Writes a single line (at most 280 characters, no trailing newline)
to /output/entry.txt. Standard library only, fully deterministic:
no network, no randomness, no timestamps, no environment input.
"""

import os

ENTRY = (
    "From Borobudur's sunrise mist and Bromo's smoking crater to "
    "rendang steaming in a Padang warung and Uluwatu's waves "
    "breaking gold at dusk, Indonesia doesn't invite you \u2014 it "
    "dares you to book the flight and find out why one visit is "
    "never enough."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
