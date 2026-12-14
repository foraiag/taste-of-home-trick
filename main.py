#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line (a named dish plus the single trick that
makes it taste like home) to /output/entry.txt, falling back to a
local output/ directory when /output is not writable.
"""
import os

LINE = (
    "Mum's beef rendang tastes like home because she stirs in coconut "
    "toasted deep mahogany at the end, so the beef falls apart in a dark, "
    "nutty, glossy sauce and Dad materialises with rice, uncalled."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"
    assert LINE.endswith(".") and "rendang" in LINE, "line must name the dish and end cleanly"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
