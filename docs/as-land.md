# Land and Agent Interfaces

A `Land` associates a `Mosaic` with a list of `Interface` objects. An interface links an agent to selectors `(tileIndex, unitPosition)` for the units it controls. The units themselves are stored in the mosaic tiles. Use `land.mosaic()` to access the mosaic and `land.setMosaic()` to replace it.

## Adding an Agent

```python
from tiledland import Action, Agent, Convex, Land, Mosaic, Unit, drawLand

land = Land(Mosaic().initLine(3))
robot = Unit(outline=convex.createArrowTip(0.6), name="Robot")
agent_id = land.appendAgent(Agent(), tileIds=[1], units=[robot])

assert agent_id == 1
assert land.agentUnit(agent_id, 1) is robot
assert land.interface(agent_id).selector(1) == (1, 1)

land.actAgentMove(agent_id, 1, Action.DIR_E)
assert land.interface(agent_id).selector(1) == (2, 1)
drawLand(land, "agent.svg", 800, 300)
```

`drawLand()` renders the land's mosaic and reserves a footer margin using `Land.margin()`. Use `drawMosaic(land.mosaic(), ...)` when only the mosaic is needed.

`appendAgent()` accepts either one tile and one unit, or two lists. With lists, `zip()` ignores excess elements, so provide the same number of entries. The method assigns the agent identifier as each unit's `owner()` and appends a per-agent number to its name. It returns the new agent identifier.

Use `agentAddUnit(agentId, tileId, unit)` to add a unit later. It returns the new `(tileIndex, unitPosition)` selector.

## Identifiers and Selectors

Interface 0 is reserved during initialization and refers to the `Land` itself. Added agents receive identifiers starting from 1. Within an interface, `selector(1)` designates the first controlled unit.

A selector is not stored on the `Unit`: its `index()` remains independent metadata. `actAgentMove()` updates the interface selector after a clock-based move. Direct calls to `Mosaic.tileMoveUnit()` do not update any `Land` interface, so the application must synchronize selectors itself.

`agentUnit(agentId, unitId)` resolves a controlled unit. `interfaces()`, `interface(id)`, `agents()`, and `allUnits()` provide access to the model.

## Application Responsibility

The presence of an agent in `Land` does not trigger an automatic perception-decision-action loop. The application must orchestrate decisions and rules. Also note that `tileOrientUnit()` and `tileRotateUnit()`, used by some `Land` actions, currently ignore the requested unit position and select the first unit in the tile. See [known limits](limitations.md).
