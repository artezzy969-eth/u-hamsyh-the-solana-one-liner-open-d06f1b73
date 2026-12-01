#!/usr/bin/env python3
"""The Solana One-Liner Open entry (make.fun bounty u-hamsyh-the-solana-one-liner-open-d06f1b73).

Writes exactly one line of copy to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
Deterministic: standard library only, no network, no randomness, no time.
"""

import os

LINE = "Wall Street closes at 4 p.m. Solana never does \u2014 grab a slice of a stock at 2 a.m. on a Sunday, from your phone."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
