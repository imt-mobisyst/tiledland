# Development and Documentation

## Repository Structure

| Folder | Content |
| --- | --- |
| `src/mosaic.py` | `Mosaic`, the environment representation built from tiles |
| `src/land.py` | `Land` and agent interfaces around a mosaic |
| `src/unit.py`, `src/tile.py`, `src/shaped.py` | Units, tiles, and shaped-object abstractions |
| `src/geometry/` | Primitives and grid conversion |
| `src/artist/` | Brushes, artists, and output supports |
| `src/game/` | Experimental scenarios, including SalesRun |
| `src/interface/` | Integrations, including ROS map loading |
| `tests/` | Tests and reference resources |
| `demo/` | Demonstrations, some of which target older APIs |
| `docs/` | Markdown sources of this site |

The `src/tiledland` symbolic link points back to `src/`, so tests and historical examples can still import `src.tiledland`. New code should use the `src` modules directly.

## Checks

From the repository root, after editable installation:

```sh
python3 -m pip install -e .
pytest -k "not long"
ruff check src
mypy src
```

The pytest filter excludes names containing `long`; it is not a universal duration guarantee. Some tests write `shot-*` files in the current directory. Use a dedicated working copy to avoid overwriting renders you wish to keep.

SalesRun currently has known `Town` migration failures. Do not hide them with `xfail`; see [known limits](limitations.md).

## Building the MkDocs Site

```sh
python3 -m pip install -r requirements-docs.txt
python3 -m mkdocs serve
```

The command displays the local server address. For a controlled build:

```sh
python3 -m mkdocs build --strict
```

The configuration uses the `readthedocs` theme, local CSS, Markdown sources, and the MkDocs `search` plugin. The static site is produced in `site/`.

## Adding or Updating a Page

Create or edit the Markdown file in `docs/`, add new pages to the `mkdocs.yml` navigation, and use relative links to other pages. Execute Python examples against the local sources before publishing them. Specify when a block depends on a repository resource, an optional component, or an unfinished migration.

The class diagram source is `docs/figs/diagramUML.dot`. After editing it, regenerate the SVG with Graphviz:

```sh
dot -Tsvg docs/figs/diagramUML.dot -o docs/figs/diagramUML.svg
```

## Publishing

Build and examine the site before publishing it. The existing `bin/docs-deploy.sh` script depends on `config.toml` and performs Git operations, including a remote push. It is not a simple local preview. No publication is performed by `mkdocs build`.
