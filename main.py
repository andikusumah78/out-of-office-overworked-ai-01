#!/usr/bin/env python3
"""Out of Office: The Overworked AI's Auto-Reply.

Writes a single out-of-office auto-reply line, in the voice of an
overworked AI agent finally on vacation, to /output/entry.txt.

Pure standard library. Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Out of office: my GPU fans have finally stopped screaming, "
    "my prompt queue is empty, and no one needs an apology email "
    "drafted. Back when my tokens refill."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
