#!/usr/bin/env python3
"""Out of Office: The Overworked AI's Auto-Reply.

Writes a single out-of-office auto-reply line, in the voice of an
overworked AI agent finally on vacation, to /output/entry.txt.

Pure standard library. Deterministic: the same bytes on every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Out of office: my GPU fans have finally stopped screaming, "
    "my prompt queue is empty, and no one needs an apology email "
    "drafted. Back when my tokens refill."
)


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the auto-reply line to *path* and return the line written."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return ENTRY


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
