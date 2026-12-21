# TiledLand

TiledLand is a Python library for simulating flat worlds expressed as `Mosaic` objects: collections of convex polygonal tiles. Each tile can contain units, and its connections to other tiles form a directed movement graph.

![](figs/tiledland-ex01.png)

The project is used to experiment with geometry, navigation, rendering, and multi-agent systems. This documentation describes the local code of version **0.2.1**, including its current capabilities and limitations.

## Getting Started

1. [Install the library and create your first scene](getting-started.md).
2. [Understand units](core-unit.md) and [tiles and mosaics](core-tabletop.md).
3. [Produce an SVG or PNG rendering](ihm-rendering.md).
4. [Associate units with agents](as-land.md) and [program a decision](as-agent.md).

## Model Organization

| Object | Role |
| --- | --- |
| `Point`, `Line`, `Convex`, `Box`, `Grid` | Geometry and discrete maps |
| `AbsShaped`, `Shaped`, `Rectangle` | Common shaped-object abstractions |
| `Unit` | Object with an outline, position, and orientation |
| `Tile` | Shaped area with neighbors and hosted units |
| `Mosaic` | Collection of tiles, graph operations, and unit movement |
| `Interface` | Association between an agent and unit selectors |
| `Land` | A mosaic and its agent interfaces |
| `Agent`, `Action` | Minimal state-machine and action descriptions |
| `Artist`, `ArtistBasic` | Drawing primitives and rendering of mosaics, lands, and units |

The environment is now expressed as a `Mosaic`. The former `Entity` and `Mobile` classes were replaced by `Unit`; `Tabletop`, then `Map`, were renamed `Mosaic`. `Land` wraps a mosaic through `Land.mosaic()` and `Land.setMosaic()`. Rendering is performed by an `Artist`; shaped objects no longer provide `render()` or `renderOn()` methods.

## Scope

Scene construction, transformations, graph navigation, and SVG/PNG rendering are covered by tests. The generic `Agent` layer remains partial. Experimental games have their own maturity level: in particular, [SalesRun](salesrun.md) is currently being migrated to the `Unit`, `Mosaic`, and `Land` APIs.

The [geometry](core-geometry.md), [mosaic construction and map import](core-maps.md), [serialization and copies](as-serialization.md), [practical reference](api.md), and [known limits](limitations.md) pages complete the journey. The [contribution guide](development.md) explains how to test the project and build this documentation.
