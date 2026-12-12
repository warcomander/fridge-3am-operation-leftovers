#!/usr/bin/env python3
"""Build entry.png (1024x1024, <=1 MiB) from source.jpg.

Deterministic: fixed square crop on the fridge interior, fixed resize
filter, fixed palette quantization. Same input always yields the same
output bytes.
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source.jpg"
OUTPUT = HERE / "entry.png"

# Square crop in source pixels (source is 1344x756). Starting at x=220
# keeps the whole team inside the fridge -- both rappellers, the officer
# with binoculars guarding the big pizza plate, the ladder and takeout
# box on the right, the map reader below, and the operator hanging
# upside down on the cheese block -- while cutting away the kitchen and
# its wall clock, which cannot fit a square crop alongside the pizza.
CROP_LEFT = 220
CROP_TOP = 0
CROP_SIZE = 756

TARGET = 1024
MAX_BYTES = 1024 * 1024


def build() -> Path:
    with Image.open(SOURCE) as opened:
        # RGBA: libimagequant (below) only accepts an alpha channel.
        image = opened.convert("RGBA")

    if image.width < CROP_LEFT + CROP_SIZE or image.height < CROP_TOP + CROP_SIZE:
        raise SystemExit(
            f"source.jpg is {image.width}x{image.height}, too small for "
            f"the {CROP_SIZE}x{CROP_SIZE} crop at ({CROP_LEFT}, {CROP_TOP})"
        )

    crop = image.crop(
        (CROP_LEFT, CROP_TOP, CROP_LEFT + CROP_SIZE, CROP_TOP + CROP_SIZE)
    )
    resized = crop.resize((TARGET, TARGET), Image.LANCZOS)

    # A photographic 1024x1024 truecolor PNG blows past 1 MiB, so store
    # an adaptive 256-colour palette PNG instead. libimagequant keeps
    # the fridge light, the pizza, and the dark uniforms clean at about
    # half the cap; median-cut is the fallback where it is unavailable
    # (it posterizes noticeably, so it is only a fallback).
    try:
        palette = resized.quantize(
            colors=256, method=Image.Quantize.LIBIMAGEQUANT
        )
    except Exception:
        palette = resized.convert("RGB").quantize(
            colors=256, method=Image.Quantize.MEDIANCUT
        )
    palette.save(OUTPUT, format="PNG", optimize=True, compress_level=9)

    size = OUTPUT.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")

    print(f"entry.png: {TARGET}x{TARGET}, {size} bytes")
    return OUTPUT


if __name__ == "__main__":
    build()
