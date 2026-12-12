#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "I didn't drop you; I moved you to the guest network at 11:30, "
    "where parental controls say your bedtime was an hour ago."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
