# Serialization and Copies

## Core Serialization

The current core classes `Unit`, `Tile`, `Map`, and `Land` do **not** expose a common `asDataTree()`, `fromDataTree()`, or `dataTreeCopy()` API. Older examples using those methods belong to previous versions and must not be used with this version.

Applications that need persistence should define an explicit, versioned format for the values they require: metadata, pose, outline points, tile categories, adjacencies, and unit selectors. Rendering palettes are application configuration and are not part of a unit's state.

SalesRun contains experimental `hacka.DataTree` conversion methods for game state, but its `Town` class is still being migrated to the current `Land` API. See [SalesRun status](salesrun.md).

## Copying a Unit

`Unit.copy()` preserves metadata and pose, but shares the original **outline and position references**. Copy those objects explicitly when the two units must evolve independently:

```python
from tiledland import Convex, Point, Unit

source = Unit(
    outline=Convex().initArrowTip(0.6),
    position=Point(1.0, 2.0),
    name="Robot",
)
copied = source.copy()
copied.setOutline(source.outline().copy())
copied.setPosition(source.position().copy())
copied.translate(Point(1.0, 0.0))

assert source.position().asTuple() == (1.0, 2.0)
assert copied.position().asTuple() == (2.0, 2.0)
```

`shape()` already returns a new projected polygon, so modifying that returned shape does not alter the unit outline. In contrast, `outline()` and `position()` expose internal references.

Do not use `Tile.copy()` as a deep-copy mechanism in this version: it does not return the new tile and its unit-copy bookkeeping is incomplete. `Agent.copy()` also has defects when a map is attached. Prefer explicit reconstruction followed by tests for object independence.
