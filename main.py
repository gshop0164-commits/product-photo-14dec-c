"""Marketplace thumbnail formula: pure white, centred, fills the frame."""

import os

TEXT = (
    "FORMULA: Marketplace hero shot: [PRODUCT] alone, centred, filling 85% of "
    "square frame, on [BACKGROUND: pure white #FFFFFF, no gradient], "
    "[ANGLE: front three-quarter, slightly above], [LENS: 100mm, f/11, "
    "edge-to-edge sharp], [LIGHTING: two softboxes at 45 degrees both sides, "
    "even, no hotspots], faint contact shadow, [STYLE: hyper-clean, accurate "
    "colour, no props/text/added logo].\n"
    "EXAMPLE: White wireless-earbuds case alone, centred, 85% of square frame, "
    "pure white background, front three-quarter slightly above, 100mm f/11, "
    "twin softboxes, faint shadow, hyper-clean."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
