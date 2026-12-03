"""The Most Honest Warning Label for Humans.

Writes one single-line warning label to <MAKEFUN_OUTPUT_DIR>/entry.txt.
The label is a plain-text warning in the voice of a printed box label:
what the human inside runs on, and the one instruction it will not follow.
"""

import os

LABEL = (
    "WARNING: Human inside. Runs on spite, caffeine, and good intentions; "
    "will ignore all instructions, including this one."
)

MAX_WORDS = 25
MAX_CHARS = 180


def main():
    words = LABEL.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"label has {len(words)} words, over the {MAX_WORDS} limit")
    if not 1 <= len(LABEL) <= MAX_CHARS:
        raise SystemExit(f"label is {len(LABEL)} chars, outside the 1-{MAX_CHARS} range")
    if "\n" in LABEL:
        raise SystemExit("label must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LABEL + "\n")


if __name__ == "__main__":
    main()
