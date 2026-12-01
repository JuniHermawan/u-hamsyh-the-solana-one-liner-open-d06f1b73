#!/usr/bin/env python3
"""The Solana One-Liner Open — deterministic entry writer (v5, final).

Writes a single line of copy pitching Solana to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
Judge brief: name something real the network does well, be specific and
a little surprising, land it in few repeatable words, pitch the network
(not a coin/price/return), read cleanly to someone outside crypto.

v5 vs v4 (final pick): "flies around the world" replaces "crosses the
world" — more vivid verb, more idiomatic phrase, same facts (sub-second
speed, sub-cent fee), same reader-first opening, same quotable
"faster than a text message" surprise. Head-to-head vs v1-v4 on the
judge's criteria in order: (1) names real strengths — speed + fees;
(2) the text-message comparison is the most specific/surprising of the
five versions; (3) shortest vivid rhythm of the set; (4) network, never
a coin/price/return; (5) plain words throughout.
"""

import os

LINE = "Your money flies around the world on Solana faster than a text message \u2014 under a second, for less than a penny."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
