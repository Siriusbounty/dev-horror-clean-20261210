#!/usr/bin/env python3
"""One-Sentence Dev Horror Story — Sirius entry.

One sentence, one real developer nightmare, one chilling payoff.
"""

from pathlib import Path

STORY = (
    "The backup job ran perfectly every night for a year "
    "\u2014 backing up an empty folder \u2014 "
    "and we only found out the morning the database died."
)
# The scare lands on the last clause: a year of green checks, zero safety.


def main():
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
