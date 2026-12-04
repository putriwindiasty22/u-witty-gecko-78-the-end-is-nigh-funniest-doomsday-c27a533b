#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes exactly one line naming the day the world ends, with a short
funny reason, to /output/entry.txt.

Standard library only, deterministic, no network, no file reads.
"""

import os

ENTRY = (
    "The world ends on February 29, 2028, when the calendar finally admits "
    "it made up that extra day and deletes it \u2014 along with everything on it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
