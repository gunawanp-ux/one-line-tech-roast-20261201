#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes one single-line roast of AI to /output/entry.txt.
"""

import os

ENTRY = "AI wrote my apology email so well that even I believe I'm sorry."


def main() -> None:
    # Gate: 1 to 160 characters, a single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
