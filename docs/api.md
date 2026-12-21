# Practical Reference

This reference selects operations used in the tutorials. It is not an exhaustive description of every experimental method.

| Class | Methods | Result / Usage |
| --- | --- | --- |
| `AbsShaped` | `name()`, `category()`, `owner()`, `index()` | Read identity metadata |
| `AbsShaped` | `setName()`, `setCategory()`, `setOwner()`, `setIndex()` | Modify metadata; return `self` |
| `Unit` | `setPosition(point)`, `setOrientation(angle)`, `setPose(point, angle)` | Modify pose; angles are in radians |
| `Unit` | `position()`, `orientation()`, `outline()`, `projection()`, `box()` | Read pose, local outline, and projected geometry |
| `Unit` | `translate(vector)`, `rotate(angle)` | Apply a relative transformation |
| `Unit` | `copy()` | Copy metadata and pose while sharing outline and position references |
| `Tile` | `adjacencies()`, `units()`, `unit(i=1)` | Access neighbors and hosted units |
| `Tile` | `append(unit)`, `appendCenter(unit)`, `remove(i)` | Manage content; append methods return a position |
| `Mosaic` | `initLine`, `initGrid`, `initHexa`, `fromShapes` | Build or replace the mosaic |
| `Mosaic` | `fromGridConvexes(grid, ...)`, `fromGridRectangles(grid, ...)` | Convert a grid into a mosaic |
| `Mosaic` | `tile(i)`, `unit(i, position=1)` | Access with 1-based identifiers |
| `Mosaic` | `numberOfTiles()`, `numberOfUnits()`, `size()`, `box()`, `margin()` | Count elements and read framing data |
| `Mosaic` | `connect(a, b)`, `isEdge(a, b)`, `adjacencies(i)` | Directed graph operations |
| `Mosaic` | `tileAppendUnit(i, unit)` | Center a unit and return its integer position |
| `Mosaic` | `tileRemoveUnit(i, position)` | Return the removed unit or `None` |
| `Mosaic` | `tileMoveUnit(i, position, target)` | Return the new integer position or `None` |
| `Mosaic` | `tileClockMoveUnit(i, position, direction)` | Return `(targetTile, newUnitPosition)` |
| `Land` | `mosaic()`, `setMosaic(mosaic)` | Read or replace the land's mosaic |
| `Land` | `size()`, `tile(i)`, `box()`, `margin()` | Read mosaic shortcuts and framing data |
| `Land` | `appendAgent(agent, tileIds, units)` | Return the agent identifier |
| `Land` | `agentAddUnit(agentId, tileId, unit)` | Add a controlled unit and return its selector |
| `Land` | `agentUnit(agentId, unitId)`, `interface(agentId)` | Resolve an agent's unit or interface |
| `Land` | `actAgentMove()`, `actAgentOrient()` | Execute clock-based actions and maintain selectors |
| `Agent` | `setStateProcessus(method)`, `runStateProcessus()` | Define and execute a state |
| `Action` | `identifier()`, `attributes()`, `attribute(i=0)` | Read an intention |
| `Artist` | `fit(mosaicOrLand)`, `fitBox(box, margin)`, `flip()` | Framing and output finalization |
| `ArtistBasic` | `drawUnit()`, `drawTile()`, `drawMosaic()`, `drawLand()` | Draw model objects |
| `artist` module | `openSVG()`, `openPNG()`, `openFile()` | Create a configured artist |
| top-level module | `drawUnit()`, `drawMosaic()`, `drawLand()` | One-call SVG or PNG export |

## Conventions to Remember

- Tiles, unit positions within a tile, and interface unit identifiers start at 1; action attributes start at 0.
- `Unit.index()` is logical metadata, not its position in a tile.
- A `Mosaic` is the environment representation. A `Land` wraps one and exposes it with `mosaic()`. `drawMosaic()` renders a mosaic directly, while `drawLand()` uses the land's footer margin.
- `Artist.fit()` reads `box()` and `margin()` from the rendered object; use it with a `Mosaic` or a `Land`. `fitBox()` requires an explicit margin tuple `(top, right, bottom, left)` and is the correct choice for a `Unit` or another shaped object.
- Angles use radians; clock directions use integers from 1 to 12, with 0 commonly meaning no move.
- A construction method often returns `self`, but not always. In particular, unit insertion and movement return integer positions.
- Several accessors return mutable internal objects, not copies.
- Methods with important defects are listed in [known limits](limitations.md).
