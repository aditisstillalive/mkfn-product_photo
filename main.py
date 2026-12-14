"""Product photo prompt formula: writes one fill-in template plus one filled example to /output/entry.txt.

The template is built from a slot table, and the example is the same template with the
slots resolved, so the example can never drift from the formula it demonstrates.
"""
import os
import re

OUT_DIR = "/output"
CHAR_CAP = 780      # the gate: 1..780 characters
WORD_CAP = 120      # the brief: under 120 words in all

# The one slot a seller rewrites, with a hint for how to fill it.
PRODUCT_SLOT = ("PRODUCT", "size, color, material, item")

# Every photographic decision is a named slot with its locked default, so a new
# product needs no other change. Order is the order an image model reads best:
# framing, then set, light, camera, look.
SLOTS = [
    ("FRAMING", "centered, filling 70% of square frame"),
    ("BACKGROUND", "seamless white"),
    ("LIGHTING", "softbox 45° left, bounce card right, soft shadow beneath"),
    ("ANGLE", "15° downward three-quarter"),
    ("LENS", "100mm macro, f/11, all sharp"),
    ("STYLE", "photorealistic, true color"),
]

# The second permitted swap: a white product vanishes on white.
WHITE_PRODUCT_RULE = "white product: background light grey"

EXAMPLE_PRODUCT = "a 30 ml amber glass dropper bottle of rosehip face oil"


def slot(name: str, default: str) -> str:
    """A locked slot: square brackets, already filled with its default."""
    return f"[{name}: {default}]"


def fill_in(name: str, hint: str) -> str:
    """The seller's fill-in: curly braces, so it reads as different from the locked slots."""
    return f"{{{name}: {hint}}}"


def template() -> str:
    body = ", ".join(slot(n, d) for n, d in SLOTS)
    return f"E-commerce studio photo of {fill_in(*PRODUCT_SLOT)}, {body}, no props, no text."


def fill(tpl: str, product: str) -> str:
    """Resolve the template: the fill-in takes the product, every locked slot its default."""
    out = tpl.replace(fill_in(*PRODUCT_SLOT), product)
    return re.sub(r"\[[A-Z]+: ([^\]]+)\]", r"\1", out)


def entry() -> str:
    tpl = template()
    return (
        f"TEMPLATE: {tpl}\n"
        f"Swap only {{{PRODUCT_SLOT[0]}}} ({WHITE_PRODUCT_RULE}); keep every other slot.\n\n"
        f"EXAMPLE: {fill(tpl, EXAMPLE_PRODUCT)}\n"
    )


def check(text: str) -> None:
    words = len(text.split())
    assert 0 < len(text) <= CHAR_CAP, f"{len(text)} chars over the {CHAR_CAP} cap"
    assert words < WORD_CAP, f"{words} words, must be under {WORD_CAP}"
    example = text.split("EXAMPLE:", 1)[1]
    assert "[" not in example and "{" not in example, "example left a slot unfilled"


def main() -> None:
    text = entry()
    check(text)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
