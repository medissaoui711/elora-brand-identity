# ÉLORA — 02B Exact-Size Raster Screening 06

**Date:** 2026-12-03  
**Status:** Exploratory technical screening — not an approval gate  
**Source study:** `EMBLEM-02B-REPRODUCTION-TEST-05.svg`

## Purpose

Move beyond proportional vector illustrations by rendering the three 02B counterform constructions into PNG canvases at exact dimensions: 16 × 16, 24 × 24, and 32 × 32 pixels.

## Reproducible output

The script at [scripts/render_02b_raster_tests.py](../../../../scripts/render_02b_raster_tests.py) creates nine transparent PNG files:

| Construction | 16 px | 24 px | 32 px |
|---|---|---|---|
| 02B–A — Baseline | PNG | PNG | PNG |
| 02B–B — Reinforced | PNG | PNG | PNG |
| 02B–C — Widened | PNG | PNG | PNG |

Output folder: `generated/`  
Dependency: `cairosvg` (`python -m pip install cairosvg`)

Run from the repository root:

```bash
python scripts/render_02b_raster_tests.py
```

## Initial observation

A local render was generated and inspected at 16 px and 32 px for the reinforced construction (02B–B). The E counterform is visibly more constrained at 16 px; the 32 px rendering is more distinguishable. This is a preliminary visual observation only, not a comparative usability result or a pass/fail certification for all variants.

## Limitations

- The PNGs are exact-size raster outputs from the exploratory geometry encoded in the script; they are not browser screenshots or tests across real devices and display densities.
- The geometry in this screening script is a normalized test construction based on the study 05 variants. It does not replace or modify the source SVG artwork.
- No 12 mm physical print, foil, embossing, engraving, or production-process sample has been tested.
- No trademark or similarity review has been completed.
- No variant is selected or approved by this test.

## Next validation gate

Compare all nine PNGs at native 100% display scale, then test the shortlisted construction in a real 12 mm print sample and likely foil/engraving processes. The owner retains the final selection decision.
