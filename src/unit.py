from .geometry import convex, Convex, Point, radian
from .shaped import AbsShaped

class Unit(AbsShaped) :
    # Initialization / Destruction:
    def __init__(self,
            shape= None, position= None, orientation=0.0,
            category=0, owner=0, index=0, name="Unit"):
        super().__init__(category, owner, index, name)
        if shape is None :
            shape= convex.createSquare(1.0)
        if position is None :
            position= Point()
        self._shape= shape
        self._position= position
        self._orientation= radian(orientation)
        
    def copy(self):
        cpy= type(self)(
            self._shape, self._position, self._orientation, 
            self._category, self._owner, self._index, self._name
        )
        return cpy

    # Shape Accessor: 
    def position(self):
        return self._position

    def orientation(self):
        return self._orientation

    def radius(self):
        return self._shape.radius()
    
    def projection(self):
        shape= self._shape.copy()
        shape.rotate( self.orientation() )
        shape.translate( self.position() )
        return shape
    
    # Accessor: 
    def shape(self):
        return self._shape
    
    # Construction:
    def setShape( self, aConvex):
        self._shape= aConvex
        return self

    def setPosition(self, p):
        self._position= p
        return self

    def setOrientation(self, orientation):
        self._orientation= radian(orientation)
        return self

    def setPose(self, position, angle):
        self.setPosition( position )
        self.setOrientation( angle )
        return self

    # Construction - Classic Shapes
    def setShapeSquare(self, size= 1.0):
        self.setShape( convex.createSquare(size) )
        return self

    def setShapeRegular(self, size= 1.0, numberOfVertex= 6):
        self.setShape( convex.createRegular(size, numberOfVertex) )
        return self

    def setShapeArrowTip(self, size= 1.0, theta= 0.0):
        self.setShape( convex.createArrowTip(size, theta) )
        return self

    # Transform:
    def rotate(self, angle):
        self.setOrientation( self._orientation+angle )
        return self
    
    def translate(self, vector):
        self._position+= vector
        return self

def listOfDefaultUnits(numberOfUnits= 8, unitSize= 0.8):
    names= ['x'] + [ chr( ord('A') + i%26 ) for i in range(numberOfUnits) ]
    return [
        Unit( convex.createArrowTip(unitSize), name= names[i] )
        for i in range(numberOfUnits)
    ]

def listOfArrowTipUnits(arrowtipSizes, arrowtipAngles= None, names= None):
    s= len(arrowtipSizes)
    if arrowtipAngles is None :
        arrowtipAngles= [ 0.0 for i in range(s) ]
    if names is None :
        names= ['x'] + [ chr( ord('A') + i%26 ) for i in range(s-1) ]
    return [
        Unit( convex.createArrowTip(s).rotate(a), name= n )
        for s, a, n in zip( arrowtipSizes, arrowtipAngles, names )
    ]

