#!/usr/bin/env python3
"""Sambal and Grandmothers — Indonesia in one line.

Writes the single-sentence entry to /output/entry.txt. Stdlib only.
"""
import os

LINE = (
    "Come to Indonesia, where breakfast can be rendang, volcanoes guard "
    "emerald rice terraces, 700 languages say welcome, and every island "
    "insists its sambal, and its grandmother, is the best."
)


def main():
    # Gate: one line, at most 280 characters.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
