#!/usr/bin/env python3
"""Write a one-star review of planet Earth by a disappointed alien tourist.

Entry for the make.fun competition
"One-Star Earth: An Alien's Verdict"
(u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1).

The gate expects /output/entry.txt, UTF-8, 1-250 characters, at most
two sentences. This script validates the entry before writing it.
"""

import os
import re
import sys
from pathlib import Path

ENTRY = (
    "The complimentary atmosphere was pleasant, but the locals insist on "
    "spending a third of the stay unconscious in private boxes, then "
    "queueing in metal pods to complain about it. "
    "One star; would not be abducted again."
)


def count_sentences(text: str) -> int:
    """Count sentences by terminal punctuation (. or ?) at a word boundary.

    A trailing fragment without terminal punctuation also counts as a
    sentence, so an unterminated third clause cannot slip past the gate.
    """
    stripped = text.strip()
    if not stripped:
        return 0
    terminators = re.findall(r"[.?]+(?=\s|$)", stripped)
    count = len(terminators)
    if not re.search(r"[.?]$", stripped):
        count += 1
    return count


def validate(entry: str) -> str | None:
    """Return an error message if the entry breaks a gate rule, else None."""
    if not 1 <= len(entry) <= 250:
        return f"entry length {len(entry)} is outside 1-250 characters"
    if "!" in entry:
        return "entry must not contain exclamation marks"
    sentences = count_sentences(entry)
    if sentences > 2:
        return f"entry has {sentences} sentences; at most two are allowed"
    if sentences == 0:
        return "entry must contain at least one sentence"
    return None


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {output_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
