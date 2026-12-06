"""Hot Take — one unhedged sentence about AI coding agents.

The entry is a single sentence arguing that prompting an agent
you cannot review is not a skill worth rewarding.
"""

import os

HOT_TAKE = "If you cannot review a diff, you should not be allowed to prompt the agent that wrote it."

MIN_CHARS = 1
MAX_CHARS = 199


def check_take(take):
    """Refuse anything that is not exactly one sentence in range."""
    if "\n" in take or "\r" in take:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(take) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(take))
        )


def main():
    check_take(HOT_TAKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(HOT_TAKE + "\n")
    # Read it back and confirm the file holds exactly the entry.
    with open(target, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != HOT_TAKE + "\n":
        raise ValueError("written file does not match the entry")
    print("wrote %d chars to %s" % (len(HOT_TAKE), target))


if __name__ == "__main__":
    main()
