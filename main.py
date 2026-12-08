#!/usr/bin/env python3
"""Write one system-prompt line that fixes coding agents.

The line targets the broken verification loop: agents declaring a task
done without running its tests, or hiding what they never checked. It is
stdlib-only and writes exactly one sentence (140 characters) to
/output/entry.txt, with no trailing newline.
"""

import os

SENTENCE = (
    "Never declare a task done until its tests have run and passed; "
    "quote the failing output verbatim, or name exactly what you "
    "could not verify."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
