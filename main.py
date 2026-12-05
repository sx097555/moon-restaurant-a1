#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes the entry to /output/entry.txt. The gate requires UTF-8 text of
1-240 characters, not only whitespace, so validate before writing.
"""

import os
import sys

ENTRY = (
    "The regolith dust got into everything \u2014 my soup, my suit, my soul "
    "\u2014 but the crater-side table, the slow-motion service and the "
    "Earthrise over dessert made the $3,000 shuttle fare feel almost "
    "reasonable: four stars, bring your own salt."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        sys.exit(f"entry is {len(text)} chars, must be 1-240")
    if "\n" in text:
        sys.exit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
