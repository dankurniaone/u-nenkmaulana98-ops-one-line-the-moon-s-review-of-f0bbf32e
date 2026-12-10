#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — round 2 fix.

Mechanism change from round 1: r1 was the abandoned-artifacts beat
(first words, two golf balls left behind). Round 2 flips the power:
the Moon is the one with a side Earth has never seen. Tidal locking
means Earth only ever sees the near side, so the far side is a
concrete Moon-specific observation and a judgment only the Moon
could make.

Tournament (specificity/surprise/freshness, max 15): incumbent r1
golf balls 4/3/2 = 9; leaving at 3.8 cm/yr 5/5/3 = 13; telescope
1609 5/4/4 = 13; eclipse two minutes 4/4/4 = 12; far side
5/5/4 = 14, winner. Round signal: r1 902/2466, score 533511;
neighbours 897-905 are tides and flag/golf-ball lines, so the
tides and abandoned-artifact families are saturated.
"""

import os

LINE = "Four billion years, and from Earth you have only ever seen one face of mine. The other side is still waiting for its first hello."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
