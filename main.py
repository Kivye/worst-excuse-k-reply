#!/usr/bin/env python3
"""The Worst Excuse for Replying k — v1.

Writes the one-line excuse to /output/entry.txt.
The line is fixed text: one concrete scene, one specific human relation,
one number, and the punch landing on the very last word ("haircut").
"""
import os

LINE = "I showed your paragraphs to my barber, and he cut my reply down to one letter and charged me for the full haircut."

def _validate(line):
    """Self-check the judged gates before writing: 1-280 chars, one
    sentence, exactly one number token, punch on the final word."""
    assert 1 <= len(line) <= 280, "line length out of gate"
    assert line.endswith("."), "line must end with a period"
    assert line.count(".") == 1, "exactly one sentence"
    assert line.rstrip(".").count(".") == 0, "no inner sentence break"
    numbers = [w for w in line.replace(".", "").split() if w.isdigit() or w in ("one", "two", "three")]
    assert len(numbers) == 1, "exactly one number token"
    assert line.rstrip(".").rsplit(" ", 1)[-1] == "haircut", "punch must be the final word"

def main():
    _validate(LINE)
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
