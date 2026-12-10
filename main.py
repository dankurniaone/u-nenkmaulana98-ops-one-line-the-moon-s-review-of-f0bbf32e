"""The Moon's review of Earth, after four billion years of watching.

Winner of a 10-candidate tournament (specificity/surprise/freshness, max 15):
C4 sharpened scores 5/5/5 = 15. Beat 1: a concrete Moon scene — four billion
years of watching, Armstrong's first words quoted verbatim. Beat 2: the
reversal — humanity's grand arrival ends in litter (Alan Shepard's two golf
balls, Apollo 14, 1971) and abandonment ("never came back"). Runner-up was
the $25 billion / 382 kilograms Apollo-numbers line at 14; the quote plus a
named object plus the abandonment sting beats raw numbers on quotability.
First draft ran 140 chars exactly; trimmed "to me" to 134 for gate margin.
"""
import os

LINE = ("I watched you for four billion years. The first thing you said was "
        "'one small step,' then you left two golf balls and never came back.")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
