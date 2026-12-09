#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (<=200 chars) describing a cat to /output/entry.txt.
"""
import os

ENTRY = "My orange tabby Milo holds his 4 a.m. staff meeting on my chest, then knocks my glasses off the nightstand as if signing the minutes."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
