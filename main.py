#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single original inspired-by Dior Sauvage DIY EDP recipe to
/output/entry.txt. Standard library only; deterministic output.
"""

import os

# Formula check: 3.0 + 1.5 + 0.5 + 0.4 + 0.8 + 2.5 + 0.5 + 0.8 = 10.0 ml
# concentrate (200 drops at 1 ml = 20 drops); diluted 10 ml + 40 ml
# alcohol 96% = 50 ml EDP at 20%.

ENTRY = (
    "Sauvage at Home - DIY EDP (inspired-by, not the commercial scent)\n"
    "\n"
    "Concentrate (10 ml; 1 ml = 20 drops): bergamot EO bergaptene-free "
    "3.0 ml (60 drops); lavender EO 1.5 ml (30); Sichuan pepper EO 0.5 ml "
    "(10); star anise EO 0.4 ml (8); vanilla absolute 0.8 ml (16); "
    "ambroxan 10% solution 2.5 ml (50); cedarwood EO 0.5 ml (10); "
    "DPG 0.8 ml (16).\n"
    "\n"
    "Mix: 1. Stir the ambroxan solution into the DPG. 2. Add vanilla, "
    "cedarwood, then lavender, Sichuan pepper and star anise. 3. Add "
    "bergamot last. 4. Macerate 3 weeks in a dark, cool place; shake "
    "every 2 days. 5. Filter, then dilute: 10 ml concentrate + 40 ml "
    "perfumer's alcohol 96% = 50 ml EDP 20%. Rest 48 hours before use.\n"
    "\n"
    "Safety: patch test 24 h on the inner elbow first; alcohol is highly "
    "flammable - keep away from flame and heat; mix in a ventilated room; "
    "store dark, cool, below 25 C, away from children."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
