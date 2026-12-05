# TiledLand: Polygon-based simulation engine.

The main idea is to model a plane world as a collection of convex-polygon objects.
The world is mainly composed of an environment and items and agents distributed inside it with convex-based interconnected tiles for the environment.

It is more a sandbox project to test approaches than an optimized, ready-to-use, and well-documented toolbox.

The project relies on [Cairo](https://pypi.org/project/pycairo/) for PNG rendering and map loading, [PyYAML](https://pypi.org/project/PyYAML/) for map configuration, and [hacka](https://github.com/ktorz-net/hacka-py) for distributed game experiments.

- Documentation: [imt-mobisyst.github.io](https://imt-mobisyst.github.io/tiledland/)
- On github: [imt-mobisyst/tiledland](https://github.com/imt-mobisyst/tiledland)
- On PyPip: [projct tiledland](https://pypi.org/project/tiledland/)


### Get started

The _TiledLand_ project can be installed with _pip_ (directly or after cloning).
To notice that, the project is based on _pytest_ for testing.

```sh
git clone git@github.com:imt-mobisyst/tiledland.git
cd tiledland
python3 -m pip install -e .
pytest -k "not long" # skip tests marked as long by their names
```

The `demo` directory includes simple examples for _TiledLand_. Most demonstrations generate a `shot-demo.png` file. Some still target earlier APIs; use the [getting started guide](https://imt-mobisyst.github.io/tiledland/getting-started/) for a validated example.

The current core uses `Unit`, `Mosaic`, `Land`, and `ArtistBasic`. Model objects are rendered with `drawUnit()` or `drawMap()` rather than their own `renderOn()` methods.

## Documentation

The Markdown sources are in `docs/`. To build and browse them locally:

```sh
python3 -m pip install -r requirements-docs.txt
python3 -m mkdocs serve
```

The site includes a quick start, the current `Unit`/`Mosaic` API, rendering, agent interfaces, known limitations, and the status of the experimental SalesRun game.