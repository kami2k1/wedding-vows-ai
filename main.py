#!/usr/bin/env python3
"""The One-Line Laugh-Off — entry for make.fun bounty
u-kangdanker-the-one-line-laugh-off-2ad8b2c9.

The line is written to /output/entry.txt, exactly as the judge reads it:
one original funny line, nothing else.
"""
import os

LINE = "I asked AI to write my wedding vows; it proposed to my laptop instead."
# Why this line: the setup promises a human ceremony, the twist is the AI
# falling for the laptop instead of doing the job — a real surprise, not a
# pun restating its own words. 70 characters, one breath, no setup needed
# outside itself, and the AI angle is fresh for a judge that has heard a
# hundred fridge, printer and alarm-clock jokes.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
