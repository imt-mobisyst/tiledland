# Units and Transformations

A `Unit` is an `AbsShaped` object with a name, category, owner, index, outline, position, and orientation. It replaces the previous `Entity` and `Mobile` classes.

## Outline and Projected Shape

The **outline** describes the object in its local coordinate system. `projection()` returns a copy of that outline, rotated and translated according to the unit's current pose.

```python
import math
from tiledland import Convex, Point, Unit

robot = Unit(outline=convex.createArrowTip(0.8), name="Robot")
robot.setPose(Point(2.0, 3.0), math.pi / 2)

assert robot.position().asTuple() == (2.0, 3.0)
assert robot.orientation() == math.pi / 2
```

Use `setPosition()` and `setOrientation()` to change one component of the pose, or `translate()` and `rotate()` to apply a relative transformation. `outline()` returns the local shape; `projection()` returns its projection in world coordinates.

## Identity and Ownership

`name()` is a display label. `category()`, `owner()`, and `index()` are logical identifiers managed by the application.

Tile membership is managed by the `Mosaic`, not by a `location()` method on the unit. `Mosaic.tileAppendUnit()` centers the unit on a tile and returns its **1-based position in that tile**. It does not update the unit's logical `index()`. These positions can change when units are removed, so query the mosaic again instead of retaining an old position.

## Copying

`copy()` creates a new unit with the same metadata and pose, but it shares the original **shape and position references**. Copy those objects explicitly when the two units must evolve independently.

```python
from tiledland import Point, Unit

original = Unit(name="Original")
copied = original.copy()
copied.setShape(original.shape().copy())
copied.setPosition(original.position().copy())
copied.translate(Point(1.0, 0.0))

assert original.position().asTuple() == (0.0, 0.0)
assert copied.position().asTuple() == (1.0, 0.0)
```

For arrows, use `convex.createArrowTip()` as the outline. Appearance is configured through the artist palettes (`_paletteTiles` and `_paletteUnits`), rather than through a brush stored on the unit.
