#!/usr/bin/env python3
"""The Dog Reviews the Mailman — one-line dog review of the mailman.

The dog has barked at the same man for 2,190 days and he still walks up
the path like none of it ever happened. Five stars, grudgingly, for
consistency: the mailman is the only opponent the dog could never beat.
The review format is the joke — the dog rates his nemesis like a
restaurant and still gives him full marks for showing up.
"""

import os

LINE = "★★★★★ for consistency: 2,190 days of barking and he still walks up the same path like I never said anything."


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
