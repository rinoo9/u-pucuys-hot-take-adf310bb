#!/usr/bin/env python3
"""Hot Take — make.fun bounty entry (u-pucuys-hot-take-adf310bb).

Writes one unhedged, controversial-but-true sentence about AI coding
agents to /output/entry.txt. Deterministic: no network, no randomness,
no input files — the same line every run.
"""

import os

ENTRY = "If you cannot review a diff, you should not be allowed to prompt the agent that wrote it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
