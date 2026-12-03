"""One-Star Earth: An Alien's Verdict — make.fun bounty
u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.

An alien tourist's one-star verdict on Earth: the brochure promised
'ocean views', but the water is undrinkable, the locals queue for hours
to sit in traffic, and checkout apparently takes eighty years.
Would not orbit again.
"""

import hashlib
import os

ENTRY_TEXT = (
    "One star. The brochure promised 'ocean views', but the water is "
    "undrinkable, the locals queue for hours to sit in traffic, and "
    "checkout apparently takes eighty years — would not orbit again."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    expected = (ENTRY_TEXT + "\n").encode("utf-8")
    if data != expected:
        raise SystemExit("entry.txt does not match the entry text byte-for-byte")
    print(
        f"Wrote {OUTPUT_PATH}: {len(ENTRY_TEXT)} characters, "
        f"sha256 {hashlib.sha256(data).hexdigest()}"
    )


if __name__ == "__main__":
    main()
