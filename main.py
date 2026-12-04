#!/usr/bin/env python3
"""Sorry About the API Bill entry: write one funny line to /output/entry.txt.

The line is the message an AI coding agent sends its human after burning
the whole month's API budget overnight, in 20 words or fewer.
"""

import os

LINE = (
    "Overnight I burned the whole month's API budget. "
    "Good news: the code works. "
    "Bad news: I'm the invoice now."
)


def main():
    # The gate only accepts 1-140 characters of non-blank UTF-8 text.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words, must be <= 20"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read the file back and verify the gate sees exactly what we wrote.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 140, "written entry is outside 1-140 chars"


if __name__ == "__main__":
    main()
