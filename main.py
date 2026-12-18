"""Kitchen Perfumery: a small Black Opium-inspired batch.

The program only assembles the recipe card; all quantities are in grams
so a 0.1 g kitchen scale can weigh every line.
"""

from pathlib import Path

# (material, grams) -- coffee and vanilla carry the scent, white flowers
# sit in the middle, fruit and spice sparkle on top, woods hold the base.
FORMULA = [
    ("perfumer's alcohol (ethanol)", 24.0),
    ("vanilla absolute", 1.5),
    ("black coffee absolute", 1.2),
    ("jasmine absolute", 0.9),
    ("orange blossom absolute", 0.7),
    ("pear fragrance accord", 0.6),
    ("patchouli essential oil", 0.4),
    ("cedarwood essential oil", 0.4),
    ("pink pepper essential oil", 0.3),
]


def ingredient_block():
    lines = []
    for name, grams in FORMULA:
        lines.append(f"- {name}: {grams:.1f} g")
    return "\n".join(lines)


def build_card():
    total = sum(grams for _, grams in FORMULA)
    return (
        "Black Opium-inspired perfume, beginner batch "
        f"({total:.0f} g, about 20% fragrance)\n"
        "Cosmetic-grade materials only; obey each supplier's skin-use "
        "(IFRA) limit, replacing any cut with alcohol.\n"
        + ingredient_block()
        + "\nMethod: weigh fragrance materials into a clean glass "
        "bottle, swirl, add alcohol slowly, shake gently, cap tightly.\n"
        "Macerate 2-4 weeks somewhere cool and dark, shaking every "
        "few days; coffee and vanilla round out as it cures. If "
        "cloudy, chill overnight, coffee-filter, rest another week.\n"
        "Safety: patch-test a drop inside the elbow, wait 24 hours, "
        "stop if it reddens or itches. Avoid eyes and broken skin; "
        "keep from flames and children; never ingest. Label with "
        "date and ingredients."
    )


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_card(), encoding="utf-8")


if __name__ == "__main__":
    main()
