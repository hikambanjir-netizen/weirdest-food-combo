#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes the chosen one-line defence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and self-checks the competition gate:
UTF-8 text, 1-199 characters, not only whitespace, a single line.
Pure standard library; deterministic; no network, no randomness.
"""

import os
import sys

LINE = (
    "Marmite on vanilla ice cream: the salty, yeasty dark side makes "
    "the sweet taste louder \u2014 it's the villain the hero needed."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        print(f"gate fail: line is {len(text)} chars, need 1-199",
              file=sys.stderr)
        return 1
    if len(text.splitlines()) != 1 or not text.strip():
        print("gate fail: entry must be one non-blank line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    # Round-trip: the file the grader reads must itself pass the gate.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if not 1 <= len(written.strip()) <= 199 or written.strip() != text:
        print("gate fail: written file does not match the line",
              file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
