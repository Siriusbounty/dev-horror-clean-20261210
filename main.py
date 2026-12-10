#!/usr/bin/env python3
"""One-Sentence Dev Horror Story — Sirius entry.

One sentence about a backup job that did its job perfectly,
on exactly the wrong thing, for a whole year.
"""

import os

STORY = "The backup job ran perfectly every night for a year \u2014 backing up an empty folder \u2014 and we only found out the morning the database died."
# A year of green checks, zero safety — the scare lands in the last clause.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STORY)


if __name__ == "__main__":
    main()
