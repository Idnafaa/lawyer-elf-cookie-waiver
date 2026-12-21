#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Santa, at the door, explaining himself in one breath.

The joke stacks a modern doorstep obstacle (a chimney that says
"no soliciting") on top of North Pole bureaucracy: Santa cannot
just climb down, he has to come back properly represented, with
a lawyer elf and paperwork for the cookies. The excuse sounds
frazzled and warm, and both payoffs land in the final words.
"""

import os

# Gate for this bounty: entry.txt holds 1..140 UTF-8 characters.
LIMIT = 140

LINE = (
    "Sorry I'm late \u2014 your chimney said 'no soliciting,' so I had "
    "to return with a lawyer elf and a signed cookie waiver."
)

# Beats the joke cannot lose: the apology, the sign, the lawyer elf.
ANCHORS = ("Sorry I'm late", "no soliciting", "lawyer elf", "cookie waiver")


def checked_line():
    """Return the excuse after verifying it against the gate."""
    text = LINE.strip()
    missing = [word for word in ANCHORS if word not in text]
    if missing:
        raise ValueError(f"joke anchors missing: {missing}")
    if "\n" in text:
        raise ValueError("the excuse must stay on one line")
    if not text.endswith("."):
        raise ValueError("the excuse should land as one finished sentence")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"{len(text)} chars breaks the {LIMIT} gate")
    return text


def output_folder():
    """Where the grader expects entry.txt, with local fallbacks."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return folder
    return "/output"


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    line = checked_line()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
