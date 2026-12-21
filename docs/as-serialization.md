# Serialization and Copies

## Core Serialization

The current core classes `Unit`, `Tile`, `Mosaic`, and `Land` do **not** expose a common `asDataTree()`, `fromDataTree()`, or `dataTreeCopy()` API. Older examples using those methods belong to previous versions and must not be used with this version.

Applications that need persistence should define an explicit, versioned format for the values they require: metadata, pose, outline points, tile categories, adjacencies, and unit selectors. Rendering palettes are application configuration and are not part of a unit's state.

SalesRun contains experimental `hacka.DataTree` conversion methods for game state, but its `Town` class is still being migrated to the current `Land` and `Mosaic` API. See [SalesRun status](salesrun.md).

## Copying a Unit

`Unit.copy()` preserves metadata and pose, but shares the original **outline and position references**. Copy those objects explicitly when the two units must evolve independently:

```python
from tiledland import Convex, Point, Unit

source = Unit(
    shape=convex.createArrowTip(0.6),
    position=Point(1.0, 2.0),
    name="Robot",
)
copied = source.copy()
copied.setShape(source.shape().copy())
copied.setPosition(source.position().copy())
copied.translate(Point(1.0, 0.0))

assert source.position().asTuple() == (1.0, 2.0)
assert copied.position().asTuple() == (2.0, 2.0)
```

`projection()` already returns a new projected polygon, so modifying that returned shape does not alter the unit shape. In contrast, `shape()` and `position()` expose internal references.

Do not use `Tile.copy()` as a deep-copy mechanism in this version: it does not return the new tile and its unit-copy bookkeeping is incomplete. `Agent.copy()` also has defects when a mosaic is attached. Prefer explicit reconstruction followed by tests for object independence.
