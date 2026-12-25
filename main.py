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


def validate(text: str) -> str:
    """Gate checks mirroring the sealed scorer: 1-160 UTF-8 chars, one line."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"text is {len(text)} chars, limit is 160")
    if text.strip() != text or "\n" in text:
        raise ValueError("text must be a single line without padding")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
