# Installation and First Scene

## Prerequisites

The project declares Python **3.10 or later**. Its dependencies are `hacka`, `pyyaml`, and `pycairo`. Cairo is used to produce PNG images and read PNG maps; its installation may require system libraries depending on the machine.

Install TiledLand from PyPI:

```sh
python3 -m pip install tiledland
```

To work on a local clone, use an editable installation from the repository root instead:

```sh
python3 -m pip install -e .
```

Output files are written in the directory from which the program is launched.

## Creating and Drawing a Mosaic

Save this program as `first_scene.py`, then execute it with `python3 first_scene.py`:

```python
import tiledland as tild

world = tild.Mosaic().initGrid([
    [0, 0, 1],
    [0, -1, 0],
])
robot = tild.Unit(
    outline=tild.convex.createArrowTip(0.6),
    owner=1,
    name="Robot",
)
position = world.tileAppendUnit(1, robot)

tild.drawMosaic(world, "first-scene.svg", 800, 500)
assert world.numberOfTiles() == 5
assert position == 1
assert world.unit(1, position) is robot
print("Scene saved to first-scene.svg")
```

Open the SVG in a browser. Positive or zero values in the matrix define tile categories; `-1` leaves an empty spot. A category influences the tile color but does not automatically define an obstacle or a movement rule.

`tileAppendUnit()` centers the unit on the tile and returns its **1-based position in that tile**, not the unit itself. The unit's logical `index()` is a separate attribute.

## Moving an Object

```python
import tiledland as tild

world = tild.Mosaic().initLine(3)
robot = tild.Unit(name="Robot")
position = world.tileAppendUnit(1, robot)

assert world.isEdge(1, 2)
position = world.tileMoveUnit(1, position, 2)

assert position == 1
assert world.unit(2, position) is robot
tild.drawMosaic(world, "movement.svg", 800, 300)
```

`tileMoveUnit()` removes the selected unit, appends it to the destination tile, centers it, and returns its new position. It does **not** check that an edge exists, so the application must call `isEdge()` when graph-constrained movement is required. Positions can change after another unit is removed from the same tile.

Continue with [mosaic concepts](core-tabletop.md) and [rendering](ihm-rendering.md).
