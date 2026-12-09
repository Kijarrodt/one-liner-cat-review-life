#!/usr/bin/env python3
"""One-liner: your cat's one-line review of your life."""

import os

def entry_text() -> str:
    """Return the one-line review, exactly as submitted."""
    return "Two stars. You work fourteen hours a day to afford a flat I already own, then act shocked when I sit on your laptop. Also, the bowl was empty. Again."


OUTPUT = "/output/entry.txt"


def main() -> None:
    entry = entry_text()
    if len(entry) != 149:
        raise ValueError(f"entry must be 149 chars, got {len(entry)}")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
