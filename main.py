#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes the entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). The brief: one funny
line of at most 100 characters, spoken by the mosquito, naming the
time, the place in the room and the bite spot. Eight candidates were
drafted in CANDIDATES.md; the escaped-foot line won because the
sleeper's own kick exposes the toe, so the mosquito can call the bite
a tip it was left. Time (3:03 a.m.), room place (by the bedpost) and
bite spot (a toe on the left foot) are all named in the one line.
"""

import os
from pathlib import Path

ENTRY = (
    "3:03 a.m. by the bedpost: your left foot kicked off the blanket "
    "and left a toe as my tip. I bit it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    written = target.read_text(encoding="utf-8").strip()
    assert written == ENTRY
    assert "\n" not in written
    assert 1 <= len(written) <= 100, len(written)
    print(f"{len(written)} characters: {written}")


if __name__ == "__main__":
    main()
