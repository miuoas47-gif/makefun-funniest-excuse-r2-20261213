#!/usr/bin/env python3
"""Write one deadpan excuse for being late to /output/entry.txt."""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 I got caught in a wedding procession, "
    "was too polite to leave, and now I'm married to someone named Debra."
)


OUTPUT_NAME = "entry.txt"


def main() -> int:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_NAME)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
