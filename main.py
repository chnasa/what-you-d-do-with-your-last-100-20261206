#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun Growth bounty.

Writes one line (max 280 chars) to /output/entry.txt: exactly what the
last $100 is spent on and why.

Entry: tournament champion v05 (pairwise Swiss, 4 rounds, judges
groq+gemini; 2W/2D/0L, 3.0 pts) — $74 used drill + $26 screws/glue/
sandpaper to build the bookshelf my sister asked for in January.

Deterministic: no clock, no randomness, no network, no input files.
Overwrites any stale /output/entry.txt.
"""

import os

ENTRY = (
    "I'd spend $74 on a used drill and $26 on screws, wood glue and "
    "sandpaper, then build the bookshelf my sister asked for in January, "
    "because my last $100 shouldn't buy a memory \u2014 it should buy the "
    "tool that lets me make one, and a shelf outlives a dinner."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
