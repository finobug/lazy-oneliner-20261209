"""The Funniest Lazy One-Liner — make.fun entry.

One line (90/200 chars): a boss calls the narrator lazy, so the narrator
automates the job and now does nothing full-time, with benefits.
"""

import os

LINE = "My boss called me lazy, so I automated my job — now I do nothing full-time, with benefits."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 200


def check_line(line):
    """Gate self-check: the line must be a single non-empty line of 1-200 chars."""
    assert line, "entry line must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, "entry must be 1-200 chars"


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
