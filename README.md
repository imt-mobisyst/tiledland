# TiledLand: Polygon-based simulation engine.

The main idea is to model a plane world as a collection of convex-polygon objects.
The world is mainly composed of an environment and items and agents distributed inside it with convex-based interconnected tiles for the environment.

It is more a sandbox project to test approaches than an optimized, ready-to-use, and well-documented toolbox.

The project relies on the [Cairo](https://pypi.org/project/pycairo/) library for rendering ; [pyyaml](https://pypi.org/project/PyYAML) and [msgpack](https://msgpack.org/) to read/write respectively configuration and serialized-object files ; [hacka](https://github.com/ktorz-net/hacka-py) for distributed game programming.

- Documentation: [imt-mobisyst.github.io](https://imt-mobisyst.github.io/tiledland/)
- On github: [imt-mobisyst/tiledland](https://github.com/imt-mobisyst/tiledland)
- On PyPip: [projct tiledland](https://pypi.org/project/tiledland/)


### Get started

The _TiledLand_ project can be installed with _pip_ (directly or after cloning).
To notice that, the project is based on _pytest_ for testing.

```sh
git clone git@github.com:imt-mobisyst/tiled-land.git
cd tiled-land
pip install -e .
pytest -k "not long" # to shunt time consuming tests
```

The `demo` directory includes simple examples for _TiledLand_.
Most of the demonstrations generate a tabletop, rendered in a `shot-demo.png` file.

In VS-Codium terminal, for instance:

```shell
cd demo
python3 01-grid-tabletop.py 
code shot-demo.png
python3 02-hexa-world.py
python3 03-loading-gridmap.py 
```

## Documentation