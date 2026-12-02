#!/usr/bin/env python3
"""The Worst Excuse for Replying k — v1.

Writes the one-line excuse to /output/entry.txt.
The line is fixed text: one concrete scene, one specific human relation,
one number, and the punch landing on the very last word ("haircut").
"""
import os

LINE = "I showed your paragraphs to my barber, and he cut my reply down to one letter and charged me for the full haircut."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Deterministic: same bytes on every run, no trailing newline, so the
    # gate counts exactly len(LINE) characters and the tie-break size is
    # minimal for this text.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("wrote %d chars to %s" % (len(LINE), path))

if __name__ == "__main__":
    main()
