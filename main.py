#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun Growth bounty.

Writes one line (max 280 chars) to /output/entry.txt: exactly what the
last $100 is spent on and why.

Entry: tournament champion v05 (pairwise Swiss, 4 rounds, judges
groq+gemini; 2W/2D/0L, 3.0 pts). The entry text is kept as named parts
below so each part's job is visible; joining them reproduces the
champion text byte-for-byte — the text itself must never be edited.

Why each part exists (judge brief, in order):
  SPEND — says EXACTLY what the $100 buys and how much: $74 used drill
          + $26 screws/glue/sandpaper = $100, concrete amounts, no
          vague saving/investing.
  BUILD — the concrete moment: the bookshelf my sister asked for in
          January. A named person, a named month, a real build.
  WHY   — the honest turn in the final words: the last $100 should not
          buy a memory, it should buy the tool that lets me make one;
          "a shelf outlives a dinner" is the payoff that sticks.

Deterministic: no clock, no randomness, no network, no input files.
Overwrites any stale /output/entry.txt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Part 1 — the spend, stated exactly ($74 + $26 = $100).
SPEND = (
    "I'd spend $74 on a used drill and $26 on screws, wood glue and "
    "sandpaper, "
)

# Part 2 — the concrete build and the named moment (sister, January).
BUILD = "then build the bookshelf my sister asked for in January, "

# Part 3 — the why, and the honest twist in the final words.
WHY = (
    "because my last $100 shouldn't buy a memory \u2014 it should buy the "
    "tool that lets me make one, and a shelf outlives a dinner."
)

ENTRY = SPEND + BUILD + WHY


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the entry line to path; return the path written."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
