# Board:

**-- Board V1.0.x --**

## Plan Convex Geometry :

**TiledLand** aims to model spatio-temporal units and their interaction.
It is based on convex poligon shaping implemented in the geometric functionality.

- [x] Basic point, line, and polygon objects in 2D frame.
- [x] Simple rectangular boxing.
- [x] Main Convex object to represent a convex polygon.
- [x] Convex obj. min/max radius, and collision.

## Artist Vectorial Rendering :

On top of geometric objects, _Artist_ include functionalities to draw and produce visual rendering.
Artist is designed independant to graphical librairie, the glue is implemented in Support interface.

- [x] Artist abstract class
- [x] SupportSVG with no dependancy
- [x] SupportPNG Based on Cairo lib

## Tiledland collection of geometries

- [x] `Shaped` the root class with group, id and shape, a convex delimitation of the element.
- [x] `Unit`, derivated from `Shaped`, a shaped mobile object on the mosaic map.
- [x] `Tile`, derivated from `Shaped`, component of a mosaic map.
- [x] Initialize artist rendering: units can be rendered with an Artist object.

## Tiledland a Graph

The core component of TiledLand refere to the `Tiles` composing a `Mosaic` and comtainning `Units`.

- [x] `Shaped` classes, as classes hierarchie. 
- [x] `Tiles`: a tile is an `Shaped` interconnected with other tiles. 
- [x] A tile contains units. The elements are positioned in the tile. 
- [x] `Mosaic` : It contains several tiles.
- [ ] `Mosaic` derivated from `Unit. Its shape is the fusion of all contained tiles.
- [x] Implement topological clock positioning.
- [ ] append `Unit` on tile with appropriate positionning (center, then top-right corner ext.) (replace `appendCenter` by `appendPosed`)
- [ ] Mosaic: Generation from Graph (+ read SVG)
- [ ] Mosaic: Generation from Voroi, gabriel.
- [x] Grid and Hexa-grid based tabletop initilization.
- [ ] tabletop with _epsilon_ and _seam_ distance
- [ ] Multi-Compartment tiles - And use it to separate prospect from sellers in SLR.

## Multi-Agent System (MAS) framework

TiledLand define agent-based model on to of the mosaic map and its units.
Agent model a actor entiy capabla of action in a Land. 
The Land is mainly composed by a mosaic-map, a set of agents and laws mainly defininig wich actions are possible or not.
To notice that, an agent is not a Unit, but a unit could be the body of the agent in the map.

- [x] Agent's bodys: Position, clock-orientation and Convex
- [x] `Land` mainly a Mosaic, but also an Agent manager, with agents linked to the Mosaic's units.
- [ ] `Agent` can decide an action to perform.
- [ ] `RoadLand`, derived from `Land`, mainly dedicated to `Mobile` units.
- [ ] `HackaGame`: MAS component natively compatible to `HackaGame` lib. Encapsulating a basic agent for distributed computing.
- [ ] _'agent'_ vs _'behavior'_ : Think state machine...
- [ ] a 'basic' agent : with several moving strategies...
- [ ] Basic Mosaic manipulation: doSomething ... doTeleportOn(tile, agent, group).


## Game - SalesRun

Concurent Sellers running to visits prospect (potential client...).

Make it as the default/vitrine TiledLand game.

- [ ] Sellers and Prospects from Units and Town from Land.
- [x] Mission on market place (origin destination)
- [x] Hacka compatible GameMaster
- [x] First players and first of documentation.
- [x] Uncertainty with encumbered tiles
- [ ] Dedicated documentation on ktorz-net.github.io
- [ ] Handle several sellers
- [ ] MultiPlayer version
- [ ] Multiple mission and seller capacity
- [ ] encumbered value function of population/directions


**-- Board V1.1.x --**


## Artist 2.5D games Rendering :

- [ ] Convex: Search for good text zones (header, body, footer)
- [ ] Sprites...
- [ ] Play 2.5D World.
- [ ] Projection simple : (vertical ratio)
- [ ] Free Projection : (rotation + translation)


## Fast Geometry :

- [ ] Canva, Grid based collection of Convex Object...
- [ ] Have the posibility to swith on a C-based librairie.
- [ ] Make `Convex.initRegular()` centered on (0, 0) - with test.
- [ ] Remove rotate from Unit ?
- [ ] PointCloud (potentially from Scan) to Envellope: a centered and ordered PointCloud.
- [ ] Based on an appropriation of BOX2D c-library ?
- [ ] Georeferenced solution (import GIS Data)
- [ ] Encapsulate _Convex_ in _Motif_ object (ie. one or several join convexes)


## Tiledland Project 

- [ ] Establish code conventions.
- [ ] Create agent that check Code Convention.
- [ ] All setMethode should return self.
- [ ] That all method are directly tested like (shapeDistance).
- [ ] Push tiledland on pypip.
- [ ] Specific _imt-mobisyst_ webpages.
- [x] Write doc contents.
- [ ] labelise test cases : `fast` and `long`.

## Web IHM

- [x] Artist + support architectur.
- [x] SVG Support and PNG Support with Cairo.
- [ ] Interactive Simulation (Move-To).
- [ ] With Sprites.


## Robotique

- [x] Transform GridMap to TiledLand.Mosaic.
- [ ] Integrate TiledLand in Tiled ROS packages.
- [ ] Be resilent to hugly tabletops.
- [ ] Be resilent on 'all' ".png" format. 
- [ ] Cloud point on frontiere cell (position on frontiers not cell center).
- [ ] Correction on colliding convexes paving a matter.



## Game - Pick n' Del

Multi-Modal (Dynamic) Pick-up and Delivery with hiden random congestion.

## Game - Chopes

Catch-me if you can, from RIP-Astrid.


## Game - Cofee Fleet

Multi-Path planning problem (with uncertainty).


**-- Board V2.x.x --**
