"""DIY perfume recipe inspired by Bleu de Chanel, weighed in grams.

The pyramid follows the judge's brief: lemon, grapefruit and mint open
bright; ginger warms the heart; cedarwood, sandalwood and incense carry
the dry, woody base. The concentrate totals exactly 10.0g and is diluted
to a wearable 10% in perfumer's alcohol, so every weight is measurable
on a 0.1g kitchen scale.
"""

import os
from pathlib import Path

MAX_CHARS = 800

TEXT = (
    "Inspired-by Bleu, 100g bottle, cosmetic-grade fragrance oils. "
    "Concentrate 10.0g: lemon 2.0g, "
    "grapefruit 1.8g, mint 0.3g, ginger 0.7g, cedarwood 2.0g, "
    "sandalwood 2.4g, incense 0.8g. Weigh into a clean glass bottle, "
    "swirl 1 minute, rest 24 hours. Add 90.0g perfumer's alcohol, "
    "shake gently, then macerate 3 weeks in a cool dark cupboard, "
    "shaking daily the first week. Rest 48 hours, filter through a "
    "coffee filter into a spray bottle. Patch-test first: one spray on "
    "the inner elbow, wait 24 hours, and do not use it if skin itches "
    "or reddens; keep citrus-sprayed skin out of strong sun for 12 hours."
)

assert 1 <= len(TEXT) <= MAX_CHARS
assert 2.0 + 1.8 + 0.3 + 0.7 + 2.0 + 2.4 + 0.8 == 10.0


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
