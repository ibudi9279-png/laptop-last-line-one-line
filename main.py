#!/usr/bin/env python3
"""Write the dying laptop's last line to entry.txt.

Candidate selection: I drafted about ten original lines and rejected the
stock territory the judge brief warns about (chargers, saving work, light
at the end of the tunnel). The finalists were a fan "reading my will", a
confession that the forced updates were just a bid for attention, and a
confession about 47 open tabs. The tabs line won: the specific number
makes the scene concrete, "lonely" lands as an instant twist on what all
those tabs were really for, and the voice is unmistakably the laptop's
own — a resigned deathbed confession to Chrome, its oldest companion.
It needs no setup and reads in one breath at 1% battery.
"""

import os
import sys

LINE = "Tell Chrome the 47 tabs weren't research — I was lonely."


def validate(text):
    """Gate guard: 1-120 chars, non-blank, exactly one line."""
    if not text or not text.strip():
        return "line is blank"
    if "\n" in text or "\r" in text:
        return "line is not a single line"
    if len(text) > 120:
        return "line is longer than 120 characters"
    return None


def main():
    problem = validate(LINE)
    if problem:
        print(f"refusing to write entry: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
