"""Product photo prompt formula: writes one fill-in template plus one filled example to /output/entry.txt.

The template is built from a slot table, and the example is the same template with the
slots resolved, so the example can never drift from the formula it demonstrates.
"""
import os
import re

OUT_DIR = "/output"
CHAR_CAP = 780      # the gate: 1..780 characters
WORD_CAP = 120      # the brief: under 120 words in all

# Every photographic decision is a named slot with its locked default.
SLOTS = [
    ("BACKGROUND", "seamless white sweep"),
    ("LIGHTING", "large softbox key 45° left, white bounce card right, soft contact shadow"),
    ("ANGLE", "eye level, tilted 15° down"),
    ("LENS", "100mm macro, f/11, fully sharp"),
    ("STYLE", "clean catalog look, true color"),
]

PRODUCT_SLOT = "PRODUCT"
EXAMPLE_PRODUCT = "30 ml amber glass dropper bottle of rosehip face oil"


def template() -> str:
    body = ", ".join(f"[{name}: {default}]" for name, default in SLOTS)
    return f"Studio e-commerce photo of [{PRODUCT_SLOT}], centered, {body}, square 1:1, no props, no text."


def fill(tpl: str, product: str) -> str:
    out = tpl.replace(f"[{PRODUCT_SLOT}]", product)
    return re.sub(r"\[[A-Z]+: ([^\]]+)\]", r"\1", out)


def entry() -> str:
    tpl = template()
    return f"TEMPLATE: {tpl}\n\nEXAMPLE: {fill(tpl, EXAMPLE_PRODUCT)}\n"


def check(text: str) -> None:
    words = len(text.split())
    assert 0 < len(text) <= CHAR_CAP, f"{len(text)} chars over the {CHAR_CAP} cap"
    assert words < WORD_CAP, f"{words} words, must be under {WORD_CAP}"
    example = text.split("EXAMPLE:", 1)[1]
    assert "[" not in example, "example left a slot unfilled"


def main() -> None:
    text = entry()
    check(text)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
