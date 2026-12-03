#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single one-star review of Earth, from a disappointed
seven-limbed alien tourist, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. The review text is fixed verbatim: one
specific complaint (the airport shuttle), deadpan understatement,
and a review-site verdict to close — exactly two sentences.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "The shuttle from the airport had no restraints for a seven-limbed guest, "
    "and the driver spent the entire trip arguing with a small glowing rectangle "
    "instead of the road. One star; I am filing Earth under 'do not return'."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
