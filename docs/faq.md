# Frequently Asked Questions

## Why does the installation fail on Cairo?

`pycairo` is a declared dependency. Depending on the environment, its compilation requires Cairo system components and Python development headers. Examine the installation message and install those components using the platform's tools.

SVG support does not import Cairo in its main rendering path, but the standard project installation always requires `pycairo`, and ROS map imports use Cairo. There is currently no official SVG-only installation option.

## Why does an old example call a missing class or method?

`Entity` and `Mobile` were replaced by `Unit`; `Tabletop`, then `Map`, were renamed `Mosaic`. The environment is now expressed as a `Mosaic`, and a `Land` exposes its mosaic through `Land.mosaic()`. Rendering moved from `render()`/`renderOn()` methods on model objects to `ArtistBasic`. Some demonstrations and SalesRun files still target an earlier API. Start with the [getting started guide](getting-started.md) and the [practical reference](api.md).

## What does `tileAppendUnit()` return?

It returns the new unit's **1-based integer position in the tile**, not the unit. Keep the unit reference separately or retrieve it with `world.unit(tileId, position)`. The returned position is unrelated to `unit.index()`.

## Why does my object move to the center of a tile?

`tileAppendUnit()` and `tileMoveUnit()` center the unit. For a different position within the area, set its pose after adding or moving it. Directly changing a unit's position does not update its tile membership or any `Land` selector.

## Does a tile category represent an obstacle?

Not by itself. The category is metadata used notably for palette selection. Accessibility, collision, and movement rules must be established by the scenario.

## Why does `decide()` not return an action?

`Agent.decide()` currently executes the state but discards its result. The [agents](as-agent.md) page shows direct use of `runStateProcessus()`.

## Can I launch SalesRun?

Not through the full game loop in the current working tree: `Town` is still being migrated to the current `Land` API. The standalone `Seller` and `Prospect` units and the migration status are described on the [SalesRun page](salesrun.md).

## How do I launch the documentation?

From the repository, run `python3 -m mkdocs serve`. Dependencies and static construction are described in the [contribution guide](development.md).
