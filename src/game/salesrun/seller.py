"""
SalesRun - Seller Class

Sellers are mobile units in the town, controlled by players.
"""

import tiledland as tild
from tiledland.geometry import convex, Convex


class Seller(tild.Unit):
    def __init__(self, owner=0, enclave=0, index=0, name="Seller", mission=0):
        super().__init__(
            convex.createArrowTip(0.6),
            category=enclave,
            owner=owner,
            index=index,
            name=name,
        )
        self._mission = mission
        self._clockMove = 0

    def copy(self):
        cpy = type(self)(
            owner=self.owner(),
            enclave=self.category(),
            index=self.index(),
            name=self.name(),
            mission=self._mission,
        )
        super(Seller, cpy).__init__(
            self._shape,
            self._position,
            self._orientation,
            self._category,
            self._owner,
            self._index,
            self._name,
        )
        cpy._clockMove = self._clockMove
        return cpy

    # Accessor:
    def mission(self):
        return self._mission

    def setMission(self, iMission):
        self._mission = iMission

    def move(self):
        return self._clockMove

    def setMove(self, clockDir):
        self._clockMove = clockDir

    # state machine:
    def stateInitialize(self):
        return tild.Action(tild.Action.WAIT)

    # Accessor:
    def str(self):
        s = super().str()
        s += f" |{self._clockMove}, {self._mission}|"
        return s
