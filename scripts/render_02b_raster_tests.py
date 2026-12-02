#!/usr/bin/env python3
"""Render exact-size exploratory PNGs for the ÉLORA 02B emblem studies.

Run from the repository root:
    python scripts/render_02b_raster_tests.py

Requires:
    python -m pip install cairosvg

Outputs are written to:
    02-logo-system/logo-concepts/raster-tests/generated/

These are exploratory raster checks, not approved production artwork.
"""
from pathlib import Path
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "02-logo-system" / "logo-concepts" / "raster-tests" / "generated"

OUTER = (
    "M300 50 C242 133 158 224 158 368 C158 484 212 550 "
    "300 550 C388 550 442 484 442 368 C442 224 358 133 300 50 Z"
)
CUTS = {
    "A": "M226 288 H374 V323 H263 V364 H351 V399 H263 V440 H374 V475 H226 Z",
    "B": "M210 276 H390 V324 H258 V359 H360 V407 H258 V440 H390 V488 H210 Z",
    "C": "M198 270 H402 V320 H252 V357 H370 V407 H252 V444 H402 V494 H198 Z",
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for variant, cutout in CUTS.items():
        for size in (16, 24, 32):
            svg = (
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" '
                f'height="{size}" viewBox="0 0 600 600">'
                f'<path d="{OUTER} {cutout}" fill="#171717" '
                'fill-rule="evenodd"/></svg>'
            )
            target = OUT / f"EMBLEM-02B-{variant}-{size}px.png"
            cairosvg.svg2png(
                bytestring=svg.encode("utf-8"),
                write_to=str(target),
                output_width=size,
                output_height=size,
            )
            print(f"Rendered {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
