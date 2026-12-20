"""
SalesRun - Prospect Class

Prospects are units representing potential clients in the town.
"""

import tiledland as tild
from tiledland.geometry import convex, Convex


class Prospect(tild.Unit):
    def __init__(
        self,
        shape=None,
        position=None,
        orientation=0.0,
        category=0,
        owner=0,
        index=0,
        name="Prospect",
    ):
        if shape is None:
            shape = convex.createRegular(0.4, 8)
        super().__init__(
            shape,
            position,
            orientation,
            category,
            owner,
            index,
            name,
        )
