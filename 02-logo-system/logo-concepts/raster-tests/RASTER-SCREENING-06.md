# ÉLORA — 02B Exact-Size Raster Screening 06

**Date:** 2026-12-03  
**Status:** Exploratory technical screening — not an approval gate  
**Source study:** `EMBLEM-02B-REPRODUCTION-TEST-05.svg`

## Purpose

Move beyond proportional vector illustrations by rendering the three 02B counterform constructions into PNG canvases at exact dimensions: 16 × 16, 24 × 24, and 32 × 32 pixels.

## Reproducible output

The script at [scripts/render_02b_raster_tests.py](../../../scripts/render_02b_raster_tests.py) recreates nine transparent PNG files from the actual outer and counterform paths recorded in study 05. The generated files are committed in [generated/](generated/):

| Construction | 16 px | 24 px | 32 px |
|---|---|---|---|
| 02B–A — Baseline | [16 px](generated/EMBLEM-02B-A-16px.png) | [24 px](generated/EMBLEM-02B-A-24px.png) | [32 px](generated/EMBLEM-02B-A-32px.png) |
| 02B–B — Reinforced | [16 px](generated/EMBLEM-02B-B-16px.png) | [24 px](generated/EMBLEM-02B-B-24px.png) | [32 px](generated/EMBLEM-02B-B-32px.png) |
| 02B–C — Widened | [16 px](generated/EMBLEM-02B-C-16px.png) | [24 px](generated/EMBLEM-02B-C-24px.png) | [32 px](generated/EMBLEM-02B-C-32px.png) |

Output folder: `generated/`  
Dependency: `cairosvg` (`python -m pip install cairosvg`)

Run from the repository root:

```bash
python scripts/render_02b_raster_tests.py
```

## Initial observation

A local render was generated and inspected at 16 px and 32 px for the reinforced construction (02B–B). The E counterform is visibly more constrained at 16 px; the 32 px rendering is more distinguishable. This is a preliminary visual observation only, not a comparative usability result or a pass/fail certification for all variants.

## Limitations

- The PNGs are exact-size raster outputs from the outer and counterform paths recorded in study 05; they are not browser screenshots or tests across real devices and display densities.
- The script reproduces the three symbol path constructions from study 05 without changing the source SVG artwork.
- No 12 mm physical print, foil, embossing, engraving, or production-process sample has been tested.
- No trademark or similarity review has been completed.
- No variant is selected or approved by this test.

## Physical-size proof sheet

[Open the 12 mm A4 print comparison sheet — study 07](EMBLEM-02B-12MM-PRINT-TEST-07.svg). It places all three constructions in positive and reversed monochrome at a nominal 12 mm symbol height and includes a 20 × 20 mm measurement control. Print at 100% and verify the control square before evaluating. This is a printable test sheet, not evidence that a physical print has already been produced or inspected.

## Next validation gate

Compare all nine PNGs at native 100% display scale, then test the shortlisted construction in a real 12 mm print sample and likely foil/engraving processes. The owner retains the final selection decision.
