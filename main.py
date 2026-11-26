#!/usr/bin/env python3
"""One Emoji, One Smile.

Writes exactly one emoji to /output/entry.txt -- the one most likely
to make a stranger smile. Standard library only, no network, no
randomness: two runs produce byte-identical output.
"""

import os
import unicodedata

EMOJI = "\U0001faf6"  # 🫶 heart hands

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EMOJI

    # Exactly one emoji, 1-8 characters, a single grapheme cluster.
    assert 1 <= len(text) <= 8, "entry must be 1-8 characters"
    assert len(text.strip()) == 1, "entry must be a single character"
    assert unicodedata.category(text) == "So", "entry must be a symbol"
    assert "\n" not in text and "\r" not in text, "entry must have no newline"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
