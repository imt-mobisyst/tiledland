# Mosaics and Tile Conversion

Grid maps and ROS-style files are converted into a `Mosaic`. The conversion methods are part of `Mosaic` and replace its current tiles.

## Building from a Grid

```python
from tiledland import Grid, Mosaic, Point, drawMosaic

grid = Grid([[0, 0, 1], [0, 0, 1]], Point(0.0, 0.0), 0.5)
world = Mosaic().fromGridConvexes(
    grid, tileSize=1.0, minSizeRatio=0.1, pixelValues=[0]
)
assert world.numberOfTiles() > 0
drawMosaic(world, "map.svg", 600, 400)
```

`pixelValues=[0]` limits conversion to free space. `fromGridConvexes()` produces polygons, creates one tile per polygon, and connects nearby tiles. `fromGridRectangles()` is another path: it builds rectangles and then attempts mergers.

## Importing ROS-type Maps

Explicitly import the loader and use `Mosaic` for conversion:

```python
from tiledland import Mosaic
from tiledland.interface.ros import loadGridMap

grid = loadGridMap("tests/rsc", "small-map.yaml")
world = Mosaic().fromGridConvexes(grid, tileSize=1.0, pixelValues=[0])
assert world.numberOfTiles() > 0
```

Run this example from the root of the repository, where the test map is located. The loader reads a YAML file and its referenced PNG image using PyYAML and Cairo; it does not start a ROS node.

The YAML must provide `image`, `resolution`, `origin`, `occupied_thresh`, `free_thresh`, `mode`, and `negate`. The implementation requires `mode: trinary` and `negate: 0` or `false`. PNG images in other Cairo formats are converted to RGB24 before pixel values are read. Only the first two components of `origin` are used: map rotation is not applied.

Free, occupied, and unknown states are calculated from the file thresholds. Import does not guarantee perfect geometric coverage or constant performance on large maps; validate the resulting polygons and connections for the target scenario. The result is a single `Mosaic`, not an intermediate `Map` object.
