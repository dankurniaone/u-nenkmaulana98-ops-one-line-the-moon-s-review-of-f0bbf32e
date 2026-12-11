#!/usr/bin/env python3
"""Moon's Review of Earth, round 3.

Mechanism change: the r2 line leaned on the far side never being seen,
a poetic-waiting angle the field already owns. This line changes family
to measured retreat: the Moon drifts 3.8 centimetres farther away every
year, and after four billion years of tides it frames that distance as
a choice, not a loss. One concrete number, one quiet sting.

Verified: output exact, 110 chars, inside the 1-140 gate. Tournament
14/15 vs the r2 incumbent at 7/15. Round 1 rank 902/2466, round 2
rank 1514/3619; entries close 2026-12-12 12:45 WIB, final at deadline.
"""

import os

LINE = (
    "I drift 3.8 centimetres farther away every year. "
    "Four billion years of tides, and I'm still choosing distance."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
