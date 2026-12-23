#!/usr/bin/env python3
"""Write Santa's backup reindeer one-liner to the entry file."""

import os
import sys

LINE = "P.S., Santa's backup reindeer."


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)


if __name__ == "__main__":
    main()
