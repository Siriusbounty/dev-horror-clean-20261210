#!/usr/bin/env python3
"""One-line entry: a one-sentence dev horror story.

Writes the story to /output/entry.txt for the make.fun judge.
"""

import os

LINE = "The backup job ran perfectly every night for a year — backing up an empty folder — and we only found out the morning the database died."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
