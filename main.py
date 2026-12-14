"""The Product Photo Prompt Formula entry. Gate: 1-780 characters,
under 120 words: a fill-in template with every photographic decision
locked as a slot, plus one filled example on a specific small product.

Design: the slots are ordered the way a photographer works -- subject,
background, angle, lens, light, finish, exclusions -- so a seller
fills left to right and cannot forget the shadow or the label. The
example reuses the same slot order on a ceramic mug, proving the
template survives contact with a real product. Negative slots
(no props/hands/text/watermark) are explicit because generators add
all four uninvited.
"""

LINE = (
    "FORMULA: Studio product photo of [PRODUCT + material/color] on "
    "[BACKGROUND: seamless matte pastel], hero [ANGLE: 45-degree "
    "three-quarter], [LENS: 85mm, f/8, tack-sharp label], [LIGHT: "
    "large softbox left, rim light right], soft shadow beneath, true "
    "color, faint reflection, premium e-commerce, no props/hands/"
    "text/watermark. EXAMPLE: Studio product photo of a speckled "
    "stoneware mug in sage green on seamless warm-cream matte, hero "
    "45-degree three-quarter, 85mm f/8 tack-sharp glaze, large "
    "softbox left, rim light right, soft shadow beneath, true color, "
    "faint reflection, premium e-commerce, no props/hands/text/"
    "watermark."
)
MAX_CHARS = 780
MAX_WORDS = 120


import os


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())
    assert "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
