# SVG and PNG Rendering

`Artist` transforms world coordinates into image coordinates and delegates drawing to a support. SVG provides vector output; PNG uses Cairo. `ArtistBasic` adds palettes and knows how to draw tiles, units, mosaics, and lands.

## Simple Export

```python
from tiledland import Mosaic, drawMosaic

world = Mosaic().initGrid([[0, 1], [2, 0]])
drawMosaic(world, "map.svg", 640, 480)
drawMosaic(world, "map.png", 640, 480)
```

Dimensions are in pixels. Explicitly choose a `.svg` or `.png` extension. Export writes the indicated file and can replace an existing file. Use `drawUnit()` for a single unit and `drawLand()` to render a `Land` with its footer margin.

```python
from tiledland import Land, Mosaic, drawLand

land = Land(Mosaic().initGrid([[0, 1], [2, 0]]))
drawLand(land, "land.svg", 640, 480)
```

## Rendering Control

```python
from tiledland import Mosaic, artist

world = Mosaic().initLine(3)
painter = artist.openSVG("detail.svg", 800, 300)
painter.fit(world)
painter.drawMosaic(world)
painter.flip()
```

`fit()` adapts framing to a mosaic or land using its `box()` and `margin()`. `drawMosaic()` draws the network, tiles, and hosted units. `drawLand()` delegates to `drawMosaic(land.mosaic())`. `flip()` writes the support output and clears its canvas. Configure a non-empty mosaic before fitting it.

`Artist.fit()` calls `box()` and `margin()` on the rendered object, so it applies to `Mosaic` and `Land`. `Mosaic.margin()` returns a fixed border, while `Land.margin()` reserves a footer. For a `Unit` or another shaped object that has no `margin()` method, use `fitBox(box, margin)` with an explicit `(top, right, bottom, left)` tuple.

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
painter.fitBox(robot.box(), (10, 10, 10, 10))
painter.drawUnit(robot)
painter.flip()
```

Pass independent palette lists when artists must not share mutable brushes. The module-level `_paletteTiles` and `_paletteUnits` are the defaults, but their underscore names indicate that they are not a stable public configuration interface.

To integrate the result into an application, see the [web interface](ihm-web.md) and [desktop interface](ihm-gui.md) pages.
