#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes a single line of advice to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR). Python 3.13 standard library only,
no network, deterministic.
"""

import os

LINE = (
    "Keep one small promise to yourself today \u2014 send the email, "
    "take the walk \u2014 and that kept promise is your fresh start."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
