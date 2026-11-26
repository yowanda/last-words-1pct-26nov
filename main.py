#!/usr/bin/env python3
"""Famous Last Words at 1 Percent.

Writes the funniest one-line farewell a phone could say as its battery
hits 1 percent, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output when unset).
Deterministic: the same single line on every run. No network access.
"""

import os
from pathlib import Path

LINE = (
    "I could have died hours ago, but I held on at 1% just to watch you "
    "panic \u2014 honestly, it was the best part of my life."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
