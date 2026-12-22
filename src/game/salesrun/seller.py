"""
SalesRun - Seller Class

Sellers are mobile units in the town, controlled by players.
"""

import tiledland as tild
from tiledland.geometry import convex, Convex

class Seller(tild.Unit):
    def __init__( self, size ):
        super().__init__(
            convex.createArrowTip(size),
            name= "S"
        )
