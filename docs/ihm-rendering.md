# SVG and PNG Rendering

`Artist` transforms world coordinates into image coordinates and delegates drawing to a support. SVG provides vector output; PNG uses Cairo. `ArtistBasic` adds palettes and knows how to draw tiles, units, and maps.

## Simple Export

```python
from tiledland import Mosaic, drawMap

world = Mosaic().initGrid([[0, 1], [2, 0]])
drawMap(world, "map.svg", 640, 480)
drawMap(world, "map.png", 640, 480)
```

Dimensions are in pixels. Explicitly choose a `.svg` or `.png` extension. Export writes the indicated file and can replace an existing file. Use `drawUnit()` for a single unit.

## Rendering Control

```python
from tiledland import Mosaic, artist

world = Mosaic().initLine(3)
painter = artist.openSVG("detail.svg", 800, 300)
painter.fit(world)
painter.drawMap(world)
painter.flip()
```

`fit()` adapts framing to the object's bounding box. `drawMap()` draws the network, tiles, and hosted units. `flip()` writes the support output and clears its canvas. Configure a non-empty map before fitting it.

The same control flow works with `artist.openPNG()`. For another output path, instantiate `ArtistBasic`, call `init()` with `artist.SupportSVG` or `artist.supportCairo.SupportPNG`, and finish with `flip()`.

## Colors and Brushes

`Brush(fill, stroke, width)` describes fill color, outline color, and line width. Colors use `0xRRGGBB` integers. Tile brushes are selected by `tile.category()` and unit brushes by `unit.owner()`, modulo the palette length.

Palettes are passed to `ArtistBasic` as `paletteTiles` and `paletteUnits`. Units and tiles do not store a brush and have no `setBrush()` method.

```python
from tiledland import Brush, Unit, artist

robot = Unit(name="Robot", owner=1)
painter = artist.ArtistBasic(
    paletteUnits=[Brush(fill=0x44AA88, stroke=0x114433, width=2)]
)
painter.init("robot.svg", 400, 400, artist.SupportSVG)
painter.fit(robot)
painter.drawUnit(robot)
painter.flip()
```

Pass independent palette lists when artists must not share mutable brushes. The module-level `_paletteTiles` and `_paletteUnits` are the defaults, but their underscore names indicate that they are not a stable public configuration interface.

To integrate the result into an application, see the [web interface](ihm-web.md) and [desktop interface](ihm-gui.md) pages.
