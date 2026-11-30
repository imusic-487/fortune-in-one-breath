#!/usr/bin/env python3
"""Fortune in One Breath — entry for make.fun bounty
u-carbon-forge-fortune-in-one-breath-c5dd8626.

Writes a single-sentence fortune for a person living in 2026 to
/output/entry.txt, then re-reads it to verify the gate: UTF-8 text,
1 to 80 characters, not only whitespace, a single sentence.

Python 3.13 standard library only; no model calls.
"""

import os

FORTUNE = "A kind word spoken slowly outlasts a thousand headlines shouted in haste."

OUTPUT_PATH = "/output/entry.txt"


def verify(text: str) -> None:
    """Check the sealed gate: 1-80 chars, not only whitespace, one sentence."""
    assert 1 <= len(text) <= 80, f"length {len(text)} outside 1-80"
    assert text.strip(), "entry is only whitespace"
    assert text.count("\n") == 0, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be a single sentence"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)

    # Verify: re-read and check the gate conditions.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()

    verify(text)
    print(f"OK: {len(text)} chars -> {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
