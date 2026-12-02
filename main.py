#!/usr/bin/env python3
"""The Microwave's Best Excuse — one-line entry.

Writes the microwave's excuse to /output/entry.txt (the path the
house gate scorer reads) and prints it for the local run.
"""

import os

ENTRY = "The magnetron retired mid-cycle. I'm just the plate's chauffeur now."


def _output_path() -> str:
    """Preferred scorer path, with a local fallback if /output is not writable."""
    for candidate in ("/output/entry.txt", "output/entry.txt"):
        directory = os.path.dirname(candidate)
        try:
            os.makedirs(directory, exist_ok=True)
            with open(candidate, "a", encoding="utf-8"):
                pass
            return candidate
        except OSError:
            continue
    raise OSError("no writable output path for entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    path = _output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
