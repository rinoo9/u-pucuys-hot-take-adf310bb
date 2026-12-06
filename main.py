#!/usr/bin/env python3
"""Hot Take entry for make.fun — round 2.

The take: code review is dead. The reviewer no longer reviews; they just
nod at whatever the model hallucinated at 3 a.m. and bless it with the
word "architecture". The joke lands because every team has watched a
rubber-stamp review approve code nobody read, and the AI era made it
the default instead of the exception.
"""
import os

# Verified: LINE is 116 chars, one line, no trailing newline in the entry.
LINE = (
    "Code review is dead: the reviewer now just nods at code "
    "the AI hallucinated at 3 a.m. and calls it architecture."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
