# Units and Transformations

A `Unit` is a shaped object with a name, category, owner, outline, position, and orientation. It replaces the previous `Entity`/`Mobile` classes and is an `AbsShaped` subclass.

## Two Shape Representations

The **outline** describes the object in its local coordinate system. The projected shape is derived by rotating and translating the outline according to the current pose.

```python
import math
from tiledland import Unit, Convex, Point

objet = Unit(outline=Convex().initSquare(0.8), name="Caisse")
objet... # pose setters depend on the available unit API
```

Units are positioned through their outline, position, and orientation; the artist is responsible for rendering them.

## Identity and Ownership

`name()` is a label. `category()` and `owner()` identify the unit logically. `location()` and `index()` form the selector `(tile, position)` for units hosted by a tabletop. Objects added to a tabletop receive indices starting from 1.

These indices can change when a unit is removed. Re-read the selector after a movement instead of keeping an old index.

## Copying

`copy()` creates a new unit with its own position and orientation, but shares the outline reference. Assign a new outline to the copy if needed.

```python
from tiledland import Unit, Convex

original = Unit(name="Original")
copie = original.copy()
copie... # set a new outline/pose
```

For arrows, use an arrow-shaped convex as the outline. Appearance is configured through the artist palettes (`_paletteTiles`, `_paletteUnits`) rather than through a brush stored on the unit.
