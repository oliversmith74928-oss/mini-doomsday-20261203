#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to entry.txt inside
MAKEFUN_OUTPUT_DIR. Deterministic: no randomness, no network, no clock.
"""

import os

LINE = (
    "February 29, 2032: leap day finally demands overtime, "
    "the calendar refuses to pay, and time quits \u2014 "
    "taking the world with it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
