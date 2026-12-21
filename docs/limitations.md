# Known Limits

This page describes important limits in the current source. It is not a list of guaranteed behaviors.

## Agents and Land

| Area | Current limit | Practice to adopt |
| --- | --- | --- |
| `Agent.decide()` | Executes the state but returns `None` | Explicitly use `runStateProcessus()` |
| `Agent.copy()` | Is unreliable when a mosaic is attached and assigns the copied mosaic incorrectly | Explicitly build a new agent |
| `Agent.perceive()` / `HackaAgent` | Perception is a no-op and `HackaAgent` is empty | Define perception and transport in the application |
| `Land.selector()` | Refers to an undefined variable | Use `Land.interface(id).selector(unitId)` |
| Agent selectors | Direct mosaic edits do not update `Land` interfaces | Update selectors explicitly or use `Land` actions |

## Units, Tiles, and Mosaics

- `Unit.copy()` shares outline and position references. Copy those objects explicitly for independent units.
- `Tile.copy()` does not return the copy and has incomplete unit bookkeeping; do not use it as a deep copy.
- `Tile.setIndex()` calls the missing `Unit.setEnclave()` method when the tile contains units. Operations that reindex populated tiles can therefore fail.
- `Mosaic.tileOrientUnit()` and `Mosaic.tileRotateUnit()` ignore the requested unit position and always select the first unit in the tile. `Land` movement and orientation actions inherit this limitation.
- `tileAppendUnit()`, `tileRemoveUnit()`, and `tileMoveUnit()` manage positions in a tile, not the separate `Unit.index()` metadata.
- Core `Unit`, `Tile`, `Mosaic`, and `Land` classes do not currently provide the old `DataTree` serialization API.

## SalesRun Migration

`Seller` and `Prospect` derive from `Unit`. `Town` now supports the current `Land` constructor and `initMap()`, but its migration remains incomplete: for example, `initGrid()` still calls the removed `initTabletop()` method and other old unit/graph APIs remain. `Prospect` is not yet integrated into missions or rendering. See the [SalesRun page](salesrun.md).

## Rendering and Interfaces

- Shaped objects no longer have `render()` or `renderOn()` methods; use `ArtistBasic.drawUnit()`, `drawTile()`, or `drawMosaic()`.
- `Artist.toWorld()` currently returns `(0, 0)` and cannot convert mouse coordinates. Implement the inverse camera transform in the application when needed.
- Default palette lists and their brushes are mutable shared objects. Supply independent palettes when isolation matters.
- The model provides no locking or thread-safety guarantee.

## Scale and Robustness

`connectAllClose()` compares pairs of tiles, representing quadratic growth in the number of tiles even before polygon-distance costs. Measure performance on target mosaics.

Several validations rely on `assert`. Python's `-O` option disables them and can remove calls placed inside assertions, such as tile creation in `fromGridRectangles()`. Do not use optimized mode for this version.

## Tests

Run `pytest -q -k "not long"` from the repository root after an editable installation. At this documentation update, the suite passes against the local sources: **134 passed, 6 deselected**. Long tests and the complete SalesRun game loop still require separate validation.
