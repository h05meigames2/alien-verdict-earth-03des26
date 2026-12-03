#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single-line, two-sentence one-star review of planet Earth,
filed by a disappointed alien tourist, to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "One star. The brochure promised 'ocean views', but the water is "
    "undrinkable, the locals queue for hours to sit in traffic, and "
    "checkout apparently takes eighty years \u2014 would not orbit again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
