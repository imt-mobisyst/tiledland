"""
SalesRun - Prospect Class

Prospects are units representing potential clients in the town.
"""

import tiledland as tild
from tiledland.geometry import convex, Convex


class Prospect(tild.Unit):
    def __init__( self, size ):
        super().__init__(
            convex.createSquare(size),
            category= 0,
            name= "P",
        )
