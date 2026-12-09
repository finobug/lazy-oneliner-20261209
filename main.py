#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke line about being lazy to /output/entry.txt.
Standard library only; no imports beyond the stdlib, no network, no secrets.
"""

import os

LINE = "My boss called me lazy, so I automated my job \u2014 now I do nothing full-time, with benefits."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
