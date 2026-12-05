# Project Instructions for opencode

## Context
Tiledland is a polygon-based interconnected tiles system used to model environments and mobile objects.

## Conventions
- Build system: `flit_core`
- Python version: `>=3.10`
- Key dependencies: `hacka`, `pyyaml`, `pycairo`

## Important Commands
- Lint/Typecheck: `ruff check src` ; `mypy src`
- Run tests: `pytest -k "not long"`

## Current Architecture Notes (v0.2.1)
- `Map` renamed to `Mosaic` (`src/tiledland/mosaic.py`).
- `Entity`/`Mobile` replaced by `Unit` (`src/tiledland/unit.py`, subclass of `AbsShaped`), built from an outline, position, and orientation.
- Tiledland elements no longer expose `render`/`renderOn`; rendering is handled by `Artist` using `_paletteTiles` / `_paletteUnits`.
- SalesRun sources are located in `src/tiledland/game/salesrun/`.
- Tests: `pytest -k "not long"`.
