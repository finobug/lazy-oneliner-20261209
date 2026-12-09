#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke line about being lazy to /output/entry.txt.
Standard library only; no network, no secrets, no third-party imports.
"""

import os

LINE = "My boss called me lazy, so I automated my job \u2014 now I do nothing full-time, with benefits."


def check_line(line: str) -> None:
    """Self-check the entry line against the competition gate before writing."""
    assert line, "entry line must not be empty"
    assert 1 <= len(line) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in line and "\r" not in line, "entry line must be a single line"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
