# SalesRun

SalesRun is an experimental Hacka-based game located in `src/game/salesrun/`. Sellers move through a town to complete missions between tiles. The domain model now uses the names **`Seller`**, **`Prospect`**, and **`Town`**, replacing the former `Carrier` and SalesRun-specific `Land` names.

> **Migration status:** `Seller` and `Prospect` are usable `Unit` subclasses. `Town` can be instantiated and initialized with `initMap()`. Other old APIs remain, including `initGrid()` calling the removed `initTabletop()` method. Consequently, `GameEngine`, `GameMaster`, the players, and `launch/salesrun.py` remain experimental and are not presented here as a runnable quick start.

## Seller and Prospect Units

A `Seller` is an arrow-shaped mobile unit. In addition to the `Unit` state, it stores a mission identifier and a pending clock direction. A `Prospect` represents a potential client with a regular polygon outline and accepts the standard `Unit` constructor arguments.

```python
from tiledland import Unit
from tiledland.game.salesrun import Prospect, Seller

prospect = Prospect(owner=2, category=3, index=4)
seller = Seller(owner=1, name="Seller-A")
seller.setMission(2)
seller.setMove(3)

assert isinstance(prospect, Unit)
assert isinstance(seller, Unit)
assert prospect.owner() == 2
assert seller.mission() == 2
assert seller.move() == 3
```

`Seller.copy()` preserves its mission and pending move but, like `Unit.copy()`, shares outline and position references. `Prospect` currently uses the inherited `Unit.copy()` behavior. `Prospect` is not yet integrated into `Town` mission generation or rendering.

## Missions and Town

`Mission` stores four public values: `start`, `final`, `reward`, and `owner`. `asList()` and `asTuple()` expose them in that order, while `fromList()` restores them. Mission and player identifiers are 1-based; owner `0` denotes an unassigned mission.

The intended `Town` responsibilities are:

- derive from `tiledland.Land` and manage the town mosaic through `mosaic()`;
- host sellers and, after integration, prospects;
- maintain missions and per-tile encumbrance probabilities;
- convert game configuration and dynamic state to `hacka.DataTree` structures;
- support movement, mission assignment, completion, and scoring through the game engine.

These responsibilities describe the current source organization, not a guarantee that the full loop is operational during the migration.

## Action Vocabulary

The game engine's text protocol recognizes:

| Action | Meaning |
| --- | --- |
| `go <clockDirection>` | Set a seller's pending move, from 0 to 12 |
| `do <missionId>` | Try to accept or complete a mission at the seller's current tile |
| `pass` | No action for that seller |

`BasicBot` maintains a local `Town` model and returns `pass`. `ShellPlayer` is intended for interactive play. Both depend on the `Town` migration being completed.

## Configuration and Tests

JSON examples are available in `launch/conf-slr-*.json`; they describe a grid, tile size, encumbrance values, and a number of turns. The launcher and these examples should be revalidated after the remaining `Town` migration to `Mosaic`/`Land`.

Focused tests are in `tests/s41-game-salesrun/`:

```sh
pytest -q tests/s41-game-salesrun/test_slr_01_prospect.py
pytest -q tests/s41-game-salesrun/test_slr_01_seller.py
```

The non-long SalesRun tests pass against the local sources. The complete game loop and long tests still require validation after the remaining migration work. See [known limits](limitations.md).
