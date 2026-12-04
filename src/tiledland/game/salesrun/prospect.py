"""
SalesRun - Prospect Class

Prospects are units representing potential clients in the town.
"""

import tiledland as tild
from tiledland.geometry import Convex


class Prospect(tild.Unit):
    def __init__(
        self,
        outline=None,
        position=None,
        orientation=0.0,
        category=0,
        owner=0,
        index=0,
        name="Prospect",
    ):
        if outline is None:
            outline = Convex().initRegular(0.4, 8)
        super().__init__(
            outline,
            position,
            orientation,
            category,
            owner,
            index,
            name,
        )
