#!/usr/bin/env python3
"""Print an inspired-by Black Opium kitchen perfumery recipe."""


def recipe() -> str:
    # Grams sum to 30.00 g; safety notes stay in the output.
    parts = [
        "Night Market Espresso — inspired-by, not a dupe.",
        "Small 30 g batch (weigh, don't eyeball):",
        "perfumer's alcohol 24.00 g;",
        "vanilla absolute 10% dilution 2.40 g;",
        "coffee absolute 10% 1.20 g;",
        "jasmine absolute 10% 0.75 g;",
        "orange blossom absolute 10% 0.45 g;",
        "pear accord 10% 0.45 g;",
        "patchouli oil 10% 0.30 g;",
        "cedarwood oil 10% 0.30 g;",
        "pink pepper oil 10% 0.15 g.",
        "Total 30.00 g.",
        "Add oils to alcohol in a clean amber bottle, swirl (never shake hard), cap, label with date.",
        "Macerate 14 days cool/dark, swirl daily; cure 7 more days, then rest 48 h after any tweak.",
        "Patch test: one spray on inner elbow, wait 24 h; stop if red/itchy.",
        "Flammable, keep from flame/eyes/children; skin-safe dilutions only, never use neat absolutes.",
    ]
    return " ".join(parts)


if __name__ == "__main__":
    print(recipe())
