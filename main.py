#!/usr/bin/env python3
"""Write one office one-liner to /output/entry.txt.

The Office One-Liner Open (make.fun): a program that writes a single
short joke about office life, one sentence, 1-280 characters, no links.
"""

import os

JOKE = "The office printer only jams on urgent documents, which is how I know it can read."


def validate(text):
    """Check the entry against the competition gate: UTF-8 text of
    1-280 characters, not only whitespace, one sentence, no links."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    if text.strip().count(".") != 1 or not text.strip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(ord(ch) < 32 and ch not in "\t\n" for ch in text):
        raise ValueError("entry must not contain control characters")
    return text.strip()


def main():
    text = validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
