#!/usr/bin/env python3
"""The Worst Pizza Topping — a one-line make.fun entry.
Writes the entry text to /output/entry.txt (absolute path: the grading
sandbox runs with a read-only checkout, so a relative output dir fails)."""
from pathlib import Path

ENTRY = "Pineapple isn't the worst topping — it's the only topping brave enough to admit pizza needed a rescue mission."

def main() -> None:
    Path("/output").mkdir(exist_ok=True)
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
