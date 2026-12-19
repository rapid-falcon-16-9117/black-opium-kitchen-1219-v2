#!/usr/bin/env python3
"""Write a beginner Black Opium-inspired kitchen perfume recipe."""

import os
from pathlib import Path

RECIPE = """Black Opium-inspired perfume - 50g, 13% EDP
Grams (0.1g kitchen scale OK): coffee CO2 1.50, vanilla oleoresin 1.50, jasmine absolute 0.90, orange blossom absolute 0.70, pear fragrance oil 0.60, patchouli oil 0.60, cedarwood oil 0.40, pink pepper oil 0.30; 96% perfumer's alcohol 43.50. 6.50+43.50=50.00g.
1. In an amber bottle add patchouli, cedarwood, vanilla, coffee first: the heavy base anchors the scent and dissolves best.
2. Add jasmine, orange blossom, then pear and pink pepper last - volatile top notes evaporate fastest.
3. Add alcohol, cap, shake 1 minute.
4. Macerate 3-4 weeks cool and dark, shaking daily in week 1; resting softens the alcohol edge and melds coffee with vanilla. Filter if cloudy, fit sprayer.
5. Coffee-vanilla opening, white-floral heart, woody dry-down; 2-3 sprays wear ~6-8h.
Safety: patch-test inner elbow 24h; stop if irritated. Avoid eyes, broken skin and flames; do not ingest.
"""


FRAGRANCE_GRAMS = [1.50, 1.50, 0.90, 0.70, 0.60, 0.60, 0.40, 0.30]
ALCOHOL_GRAMS = 43.50


def self_check() -> None:
    fragrance = round(sum(FRAGRANCE_GRAMS), 2)
    total = round(fragrance + ALCOHOL_GRAMS, 2)
    assert fragrance == 6.50, fragrance
    assert total == 50.00, total
    assert round(fragrance / total * 100) == 13
    assert len(RECIPE) <= 1000, len(RECIPE)


def main() -> None:
    self_check()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
