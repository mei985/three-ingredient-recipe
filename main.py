#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""
import os
import stat

LINE = "Golden-crisp canned chickpeas over just-wilted spinach, showered with crumbled feta and a lemon squeeze at the end, taste like a $24 bistro plate."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
