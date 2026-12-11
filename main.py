#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one short DIY perfume recipe to /output/entry.txt. The recipe is an
original inspired-by formula built from the public notes of the Dior Sauvage
scent: Calabrian bergamot on top, Sichuan pepper, lavender and star anise in
the heart, ambroxan and vanilla at the base.
"""

import os

RECIPE = """Sauvage at Home - fresh spicy EDT (inspired-by formula, not the commercial scent).

Concentrate (blend in a 10 ml amber bottle, in this order). Top: Calabrian bergamot oil, 30 drops. Heart: lavender oil 18 drops, Sichuan pepper extract 8 drops, star anise oil 5 drops. Base: ambroxan 10% dilution 25 drops, vanilla absolute 10% in ethanol 15 drops. Swirl gently - about 5 ml of concentrate.

Macerate: cap, keep in a dark, cool place for 14 days, swirling once a day for the first week so the pepper, lavender and anise settle into the ambroxan-vanilla base.

Dilute: pour the concentrate into 35 ml perfumer's alcohol (190 proof) in a 50 ml spray bottle. That makes 40 ml at about 12% - an Eau de Toilette. Rest 48 hours, then chill in the fridge overnight and filter if cloudy.

Safety: patch-test one diluted drop on your inner arm and wait 24 hours. Alcohol is flammable - no flames, mix with ventilation. Store the bottle upright, dark and cool, away from children.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote /output/entry.txt (%d chars)" % len(RECIPE))


if __name__ == "__main__":
    main()
