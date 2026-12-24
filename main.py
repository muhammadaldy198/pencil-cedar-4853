"""Pencil-shavings Santal 33-inspired recipe, cedar edge first.

Virginia cedar and papyrus give the pencil-shaving dryness people
recognise, sandalwood leads, suede leather softens the sharp edge.
"""

import os

LINES = [
    "Pencil-Shavings Santal: inspired-by Santal 33, 30.0g",
    "Cosmetic-grade only. Weigh 0.1g steps, tare each time.",
    "BASE, scale 3.8g: sandalwood oil 1.5g, cedarwood 0.7g,",
    "Iso E Super 0.7g, leather accord 0.3g, musk 0.3g, cashmeran 0.3g.",
    "HEART, scale 4.9g: cypriol (papyrus smoke) 0.4g, iris 0.4g,",
    "ambroxan 10% in DPG 0.3g. Swirl 30 seconds, rest 5 minutes.",
    "TOP, scale 5.4g: cardamom 0.3g, violet accord 0.2g.",
    "Add perfumer's alcohol 24.6g, swirl. Total 30.0g, 18% EdP.",
    "Cap, shake 1 minute. Macerate cool/dark 28 days, shake daily week 1,",
    "then twice weekly. Test day 14/28: dry sandalwood leads, pencil",
    "cedar, papery smoke, soft suede, iris powder, cardamom spark.",
    "Fix: if too sharp, cedar -0.1g next batch, sandalwood +0.1g.",
    "If harsh, rest 7 days. If cloudy, chill 24h, filter once.",
    "IFRA: if a supplier limit is lower, cut it, add alcohol instead.",
    "WARNING patch test: one drop, inner elbow, wait 24h before wider use.",
    "Stop if red/itchy. Keep from eyes, flame, children. Never use neat.",
]
TEXT = "\n".join(LINES)


def main():
    base = [1.5, 0.7, 0.7, 0.3, 0.3, 0.3]
    heart = [0.4, 0.4, 0.3]
    top = [0.3, 0.2]
    assert round(sum(base), 1) == 3.8
    assert round(sum(base + heart), 1) == 4.9
    assert round(sum(base + heart + top), 1) == 5.4
    assert round(5.4 + 24.6, 1) == 30.0
    assert round(5.4 / 30.0 * 100) == 18
    for note in ("sandalwood", "cardamom", "iris", "violet", "ambroxan",
                 "leather", "papyrus", "cedar", "musk", "cashmeran"):
        assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    assert "patch test" in TEXT and "28 days" in TEXT and "IFRA" in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
