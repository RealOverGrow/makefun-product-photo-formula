#!/usr/bin/env python3
"""Product-photo prompt formula: locked slots plus a filled example.

Writes only $OUTPUT_DIR/entry.txt (default /output). Nothing else is
written anywhere; the repository tree may be read-only.
"""
import os

ENTRY = (
    'FORMULA (replace only brackets, reuse per SKU): "Studio photo: '
    "[PRODUCT: name/material/colour/size/label-position], alone, centred, "
    "70% frame height; [BACKGROUND: seamless matte #F7F3EC sweep]; "
    "[ANGLE: three-quarter front, 15° above centre]; "
    "[LENS: 85mm f/8 ISO100 1/125s, focus on label]; "
    "[LIGHTING: 5500K softbox 45° left, bounce right, soft contact shadow]; "
    '[STYLE: true-colour premium catalogue, crisp texture]. '
    "Preserve exact shape/colour/label; "
    "no props/people/glare/extra-text/distortion; square 2000×2000 sRGB.\"\n"
    'EXAMPLE: "Studio photo: cobalt-blue 250ml enamel mug, cream rim, '
    "centred white NORTH logo, alone, centred, 70% frame height; "
    "seamless matte #F7F3EC sweep; three-quarter front, 15° above centre; "
    "85mm f/8 ISO100 1/125s, focus on logo; "
    "5500K softbox 45° left, bounce right, soft contact shadow; "
    "true-colour premium catalogue, crisp texture; "
    "preserve exact shape/colour/logo; "
    "no props/people/glare/extra-text/distortion; square 2000×2000 sRGB.\""
)


def check_gate(text: str) -> None:
    # Gate: fill-in template, every photographic decision locked as a
    # slot (lighting, background, camera angle, lens, style), plus one
    # filled example on a specific small product, all under 120 words.
    words = text.split()
    assert len(words) < 120, f"entry is {len(words)} words, gate is under 120"
    for slot in ("[PRODUCT:", "[BACKGROUND:", "[ANGLE:", "[LENS:",
                 "[LIGHTING:", "[STYLE:"):
        assert slot in text, f"missing locked slot {slot}"
    assert "EXAMPLE:" in text and "250ml enamel mug" in text
    assert text.count('"') == 4  # formula prompt + example prompt


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
