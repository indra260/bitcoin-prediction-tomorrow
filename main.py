#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of 6 December 2026
(the day after entries close) to /output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no clock reads.
The forecast text is fixed at author time from market research done on
4 December 2026 (see README.md for the grounding). OUTPUT_DIR exists only
so the program can be exercised locally; the grader runs it with /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes December 6 at $54,260 \u2014 the 38.2% retracement of "
    "Dec 3's $59,774\u2192$50,855 flush. The quantum scare was headline panic, "
    "no chain broken; RSI 18 marks capitulation and the $50,914 pivot held "
    "twice. A close below $50,800 kills it, opening $49,590."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside gate 1-280"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
