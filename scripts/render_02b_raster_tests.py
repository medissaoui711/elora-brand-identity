#!/usr/bin/env python3
"""Render exact-size PNGs from the actual 02B paths in study 05.

Run from repository root:
    python -m pip install cairosvg
    python scripts/render_02b_raster_tests.py

Outputs: 02-logo-system/logo-concepts/raster-tests/generated/
"""
from pathlib import Path
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "02-logo-system" / "logo-concepts" / "raster-tests" / "generated"
OUTER = "M300 0 C242 83 158 174 158 318 C158 434 212 500 300 500 C388 500 442 434 442 318 C442 174 358 83 300 0 Z"
CUTS = {
    "A": "M226 238 H374 V273 H263 V314 H351 V349 H263 V390 H374 V425 H226 Z",
    "B": "M210 226 H390 V274 H258 V309 H360 V357 H258 V390 H390 V438 H210 Z",
    "C": "M198 220 H402 V270 H252 V307 H370 V357 H252 V394 H402 V444 H198 Z",
}

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for variant, cut in CUTS.items():
        for size in (16, 24, 32):
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 600 600">'
                   f'<path d="{OUTER} {cut}" fill="#171717" fill-rule="evenodd" transform="translate(0 50)"/>'
                   '</svg>')
            target = OUT / f"EMBLEM-02B-{variant}-{size}px.png"
            cairosvg.svg2png(bytestring=svg.encode(), write_to=str(target), output_width=size, output_height=size)
            print(target.relative_to(ROOT))

if __name__ == "__main__":
    main()
