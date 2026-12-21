# Agents and Decisions

The `Agent` class offers a minimal state machine. A state is a function that receives the agent and produces an `Action`. `Action` preserves an identifier and attributes: `WAIT=0`, `MOVE=1`, and `ROTATE=2`.

## Executing a State

```python
from tiledland import Action, Agent

def go_east(agent):
    agent.setStateProcessus(Agent.stateInfinitWait)
    return Action(Action.MOVE, Action.DIR_E)

agent = Agent(state=go_east)
action = agent.runStateProcessus()
assert action.identifier() == Action.MOVE
assert action.attribute(0) == Action.DIR_E
assert agent.runStateProcessus().identifier() == Action.WAIT
```

The default agent starts in `stateInitialize`, which produces a wait action and then selects `stateInfinitWait`. `setStateProcessus()` accepts a function or a bound method.

## Application Responsibility

An action is an intention; it does not modify the world. The application must read its identifier, determine a destination, verify the rules, and then modify the mosaic. An explicit movement loop can be:

```python
from tiledland import Action, Agent, Mosaic, Unit

world = Mosaic().initLine(2)
robot = Unit(name="Robot")
position = world.tileAppendUnit(1, robot)
agent = Agent(state=lambda current: Action(Action.MOVE, 2))
action = agent.runStateProcessus()

if action.identifier() == Action.MOVE:
    destination = action.attribute(0)  # Local convention: a tile identifier.
    if world.isEdge(1, destination):
        position = world.tileMoveUnit(1, position, destination)

assert world.unit(2, position) is robot
```

This example uses a tile identifier as an action attribute; the previous example used a clock direction. `Action` does not impose a schema: define a convention in each simulation.

## Current State

`perceive()` does not update perception. `decide()` executes the current state but discards the resulting action and returns `None`; therefore, these examples use `runStateProcessus()` directly. `perceivedBody()` and `perceivedTabletop()` expose the constructor references; the latter keeps its historical name for the `Mosaic` reference. `Agent.copy()` is not reliable when a mosaic is attached, and `HackaAgent` is an empty placeholder. See [known limits](limitations.md).

For an operational agent associated with mosaic units, use the [Land interfaces](as-land.md) and keep rule execution in the application.
