"""The perfect iced matcha latte, weighed in grams.

Gate: /output/entry.txt, UTF-8, 1-500 characters. Judge order:
on-subject recipe in grams, balanced quantities, short and simple,
clear whisking/layering order, one accurate temperature/ratio tip.
"""

import os
from pathlib import Path

# One 350 g glass. Every quantity is weighable on a kitchen scale.
MATCHA_G = 4        # ceremonial grade
WATER_G = 60        # for whisking, at 75 C
HONEY_G = 12        # sweetener, dissolved in the warm matcha
MILK_G = 180        # cold whole milk
ICE_G = 90

LINES = [
    "Perfect iced matcha latte (350g glass)",
    f"{MATCHA_G}g ceremonial matcha, {WATER_G}g water at 75°C, "
    f"{HONEY_G}g honey, {MILK_G}g cold whole milk, {ICE_G}g ice.",
    "1. Whisk matcha + water in a fast W motion, 20 seconds, until "
    "glossy and lump-free; whisk in the honey.",
    "2. Fill the glass with ice; pour the milk over it.",
    "3. Pour the matcha slowly over a spoon's back so it floats in "
    "a green layer. Stir once to drink.",
    "Tip: matcha:milk = 1:45 by weight, water under 80°C — hotter "
    "turns bitter, more milk washes it out.",
]


def build_entry():
    return "\n".join(LINES)


def verify(text):
    # The ratios the tip claims, checked against the recipe itself.
    assert MILK_G // MATCHA_G == 45
    assert MATCHA_G + WATER_G + HONEY_G + MILK_G + ICE_G == 346
    for word in ("matcha", "water", "milk", "honey", "Whisk", "layer"):
        assert word in text, word
    assert 1 <= len(text) <= 500, len(text)


def main():
    text = build_entry()
    verify(text)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
