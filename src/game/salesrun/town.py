import random, hacka

import tiledland as tild
from tiledland.geometry import Point, Convex, Box

from .prospect import Prospect
from .seller import Seller
from .team import Team

class Town(tild.Land):
    def __init__(self, name= "SalesRun", aMap= None):
        super(Town, self).__init__(aMap)
        self._name= name
        self._unitSize= 0.3
        self.initDeltaPositions()
        self._prospects= []
    
    # Initializing:
    def initialize( self, aMozaic, unitSize= 0.3 ):
        super(Town, self).initialize(aMozaic)
        self._unitSize= unitSize
        self.initDeltaPositions()
        return self
    
    def initDeltaPositions(self):
        d1= self._unitSize
        d2= self._unitSize * 0.8
        self._deltaPositions= [ Point(0.0, 0.0),
            Point(-d2, d2), Point(d2, -d2), Point(d2, d2), Point(-d2, -d2), 
            Point(d1, 0.0), Point(-d1, 0.0), Point(0.0, d1), Point(0.0, -d1),
        ]
        return self

    def clear( self ):
        super(Town, self).clear()
        self._prospects= []
    
    # Accessor: 
    def name(self):
        return self._name

    def prospects(self):
        return self._prospects
   
    def deltaPositions(self, index):
        return self._deltaPositions[ index % len(self._deltaPositions) ]

    # Prospects managment:
    def popProspect(self, iTile):
        if iTile not in self._prospects :
            newProspect= Prospect(self._unitSize)
            self.tile(iTile).appendCenter(newProspect)
            self._prospects.append(iTile)
            self._prospects.sort()
            newProspect.setIndex( len(self._prospects) )
        return self

    def removeProspect(self, iTile):
        if iTile in self._prospects :
            tile= self.tile(iTile)
            iUnit = 1
            while iUnit <= tile.numberOfUnits() :
                if type(tile.unit(iUnit)) == Prospect :
                    tile.remove(iUnit)
                else :
                    iUnit+= 1
            self._prospects.remove(iTile)
        return self

    # team of sellers: 
    def createTeam( self, spawns= [] ):
        iTeam= self.appendAgent( Team() )
        for iTile in spawns :
            index= self.teamAddSeller(iTeam, iTile)
            self.updateSellerPosition(iTile, index)
        return iTeam
 
    def teamAddSeller( self, iTeam, iTile ):
        sellerId= self.agentAddUnit( iTeam, iTile, Seller(self._unitSize) )
        return sellerId
    
    def updateSellerPosition(self, iTile, sellerId ):
        position= self._deltaPositions[sellerId%3]
        seller= self.tile(iTile).unit(sellerId)
        seller.setPose( self.tile(iTile).position()+position, seller.orientation() )
        return self
    
    # Agent's Interactions:


    # Hacka.DataTree interface:


    # Footer :

