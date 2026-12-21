# Tiles and Mosaics

`Tile` inherits from `Shaped` and adds directed adjacencies and a collection of hosted units. `Mosaic` gathers tiles and provides operations on their graph and content. It is the current representation of the environment: `Mosaic` succeeds the former `Map` and `Tabletop` names.

A mosaic can be rendered directly with `drawMosaic()`. It is also the spatial model wrapped by a `Land`, which can be rendered with `drawLand()` or accessed through `Land.mosaic()`.

## Building a Mosaic

| Method | Usage |
| --- | --- |
| `initLine(size, tileSize=1.0, separation=0.1, connect=True)` | Line of square tiles |
| `initGrid(matrix, tileSize=1.0, separation=0.1, connect=True)` | Rectangular grid |
| `initHexa(matrix, tileSize=1.0, separation=0.1, connect=True)` | Hexagonal grid |
| `fromShapes(shapes, category=0)` | Mosaic built from polygons |
| `createTile(shape, category=0)` | Add a tile from a copied polygon |
| `appendTile(tile)` | Append an existing tile and assign its index |

Initialization methods replace existing tiles. `fromShapes()` does not automatically build connections. In grid matrices, `-1` creates no tile; other values become tile categories.

```python
from tiledland import Mosaic

world = Mosaic().initHexa([[0, 0], [0, -1]])
assert world.numberOfTiles() == 3
for tile in world.tiles():
    print(tile.index(), tile.adjacencies())
```

## Connections

`connect(a, b)` creates a directed connection from `a` to `b`. To allow both directions, also add `connect(b, a)`.

```python
from tiledland import Mosaic

world = Mosaic().initLine(2, connect=False)
world.connect(1, 2)
assert world.isEdge(1, 2)
assert not world.isEdge(2, 1)
world.connect(2, 1)
```

`adjacencies(i)` provides neighbor identifiers and `edges()` provides source-target pairs. `neighbours(i)` returns `(neighbor, relativePosition, clockDirection)` tuples. `clockPosition(i, direction)` returns the neighbor in a direction, or `i` when there is no such neighbor.

`connectAllClose(distance)` connects tiles whose geometric distance is strictly lower than the threshold. This search examines all pairs; its cost increases rapidly with the number of tiles.

## Tile Content

```python
from tiledland import Mosaic, Unit

world = Mosaic().initLine(2)
robot = Unit(name="Robot")
position = world.tileAppendUnit(1, robot)
assert world.unit(1, position) is robot

removed = world.tileRemoveUnit(1, position)
assert removed is robot
assert world.numberOfUnits() == 0
```

- `tileAppendUnit(i, unit)` adds and centers a unit, then returns its 1-based position.
- `unit(i, position=1)` retrieves a unit from tile `i`.
- `tileRemoveUnit(i, position)` returns the removed unit, or `None` if the selector is invalid.
- `tileMoveUnit(i, position, target)` moves and centers a unit, then returns its new position. It does not validate the graph edge.
- `clearUnits()` removes every unit without changing tiles or connections.

Tile and unit positions start at **1**. Validate identifiers before accessing collections: `Mosaic.tile()` and `Tile.unit()` do not perform validity checks, and a zero index would select the last element through Python indexing.

`tiles()`, `units()`, and `adjacencies()` expose mutable internal collections. Modifying them directly can desynchronize counters or agent selectors; prefer model operations.

## Clock Directions

Constants `Action.DIR_N`, `DIR_E`, `DIR_S`, and `DIR_W` are respectively 12, 3, 6, and 9. Intermediate directions divide the turn into twelve sectors. Direction `0` means no movement for clock-based moves.

`tileClockMoveUnit()` returns `(targetTile, newUnitPosition)`. `tileClockOrientUnit()` and `tileRotateUnit()` currently always select the first unit of the tile, even when another position is supplied; see [known limits](limitations.md) before using them with several units per tile.
