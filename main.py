#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes one text message from an empty desk mug begging for an afternoon
refill to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure standard library, no network, deterministic.
"""
import os

TEXT = (
    "it's 3pm. your empty coffee mug here. please refill me. "
    "the pens are starting to circle."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT.strip() == TEXT and "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(f"wrote {path}: {len(TEXT)} chars")


if __name__ == "__main__":
    main()
