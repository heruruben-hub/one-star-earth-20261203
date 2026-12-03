#!/usr/bin/env python3
"""Write a one-star review of planet Earth by a disappointed alien tourist.

Entry for the make.fun competition
"One-Star Earth: An Alien's Verdict"
(u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1).

The gate expects /output/entry.txt, UTF-8, 1-250 characters, at most
two sentences. This script validates the entry before writing it.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "The complimentary atmosphere was pleasant, but the locals insist on "
    "spending a third of the stay unconscious in private boxes, then "
    "queueing in metal pods to complain about it. "
    "One star; would not be abducted again."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 250:
        print(f"entry length {len(ENTRY)} is outside 1-250 characters", file=sys.stderr)
        return 1
    if "!" in ENTRY:
        print("entry must not contain exclamation marks", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {output_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
