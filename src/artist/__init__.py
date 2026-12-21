from .support import AbsSupport, Support, SupportSVG
from . import color

class Brush():
    def __init__(self, fill= 0xff6644, stroke= 0x991100, width= 4 ):
        self.fill= fill
        self.stroke= stroke
        self.width= width

_paletteTiles= [
    Brush(0xffcd80, 0x603800, 4), # 0-Free
    Brush(0xff6644, 0x991100, 4), # 1-Red
    Brush(0x70f050, 0x20770a, 4), # 2-Green
    Brush(0x6666ff, 0x1111aa, 4), # 3-Blue
    Brush(0xfd9622, 0xdd550a, 4), # 4-Orange
    Brush(0xdd77ff, 0x8800aa, 4), # 5-Purple
    Brush(0x66ddee, 0x117799, 4), # 6-Cian
    Brush(0xffffff, 0xbbbbbb, 4), # 7-White
    Brush(0x888888, 0x555555, 4), # 8-Grey
    Brush(0x444444, 0x000000, 4)  # 9-Black
]
_paletteUnits= [
    Brush(0x603800, 0xffcd80, 4), # 10-Background
    Brush(0x991100, 0xff6644, 4), # 11-Red
    Brush(0x20770a, 0x70f050, 4), # 12-Green
    Brush(0x1111aa, 0x6666ff, 4), # 13-Blue
    Brush(0xdd550a, 0xfd9622, 4), # 14-Orange
    Brush(0x8800aa, 0xdd77ff, 4), # 15-Purple
    Brush(0x117799, 0x66ddee, 4), # 16-Cian
    Brush(0xbbbbbb, 0xffffff, 4), # 17-White
    Brush(0x555555, 0x888888, 4), # 18-Grey
    Brush(0x000000, 0x444444, 4)  # 19-Black
]

# Artist:
class Artist():
    def __init__(self):
        #  Initialize support:
        self._support= Support()

        # Initialize brush :
        self._background= 0xb86e00
        self._fontSize= 16

        # Initialize Frame :
        self._x= 0.0
        self._y= 0.0
        self._marginTop= 0
        self._marginRight= 0
        self._marginBottom= 0
        self._marginLeft= 0
        self._scale= 100.0
        self.flip()

    # Construction:
    def init(self, filePath, width, height, SupportClass= SupportSVG):
        self._support= SupportClass( width, height, filePath )
        self.flip()
        return self

    # Accessor:
    def support(self):
        return self._support

    def content(self):
        return self._support.content()

    def clear(self):
        h= self._support.height()
        w= self._support.width()
        self._support.clear()
        self._support.fillPolygon(
            [0, 0, w, w],
            [0, h, h, 0],
            self._background
        )
        return self
    
    def render( self ):
        return self._support.render()

    def camera( self ):
        return (self._x, self._y)
        
    def scale( self ):
        return (self._scale)

    def margin( self ):
        return (self._marginTop, self._marginRight, self._marginBottom, self._marginLeft)

    def frameWidth(self):
        return self._support.width()-(self._marginRight + self._marginLeft)

    def frameHeight(self):
        return self._support.height()-(self._marginTop + self._marginBottom)

    # Setters:
    def setCamera( self, x, y ):
        self._x, self._y= x, y
        return self
        
    def setScale( self, scale ):
        self._scale= scale
        return self
    
    def setMargin(self, margin):
        self._marginTop, self._marginRight, self._marginBottom, self._marginLeft = margin
        return self

    def fit(self, aBoxed):
        self.setMargin( aBoxed.margin() )
        return self.fitBox( aBoxed.box() )
    
    def fitBox( self, aBox ):
        minx, miny= aBox.leftFloor().asTuple()
        maxx, maxy= aBox.rightCeiling().asTuple()
        self.setCamera( (minx+maxx)*0.5, (miny+maxy)*0.5 )
        distx= maxx-minx
        disty= maxy-miny
        ratioX, ratioY= 1.0, 1.0
        if distx != 0.0 :
           ratioX= self.frameWidth()/distx
        if disty != 0.0 :
            ratioY= self.frameHeight()/disty
        self.setScale( min(ratioX, ratioY) )
        return self

    # Transformation World <-> Frame
    def toFrame(self, x, y ):
        centerx= self.frameWidth()*0.5 + self._marginLeft
        centery= self.frameHeight()*0.5 + self._marginTop
        dx= (x-self._x)*self._scale
        dy= (y-self._y)*self._scale
        return int(centerx+dx), int(centery-dy)

    def xListToFrame(self, xs ):
        centerx= self.frameWidth()*0.5 + self._marginLeft
        return [ int(centerx + (x-self._x)*self._scale) for x in xs ]

    def yListToFrame(self, ys ):
        centery= self.frameHeight()*0.5 + self._marginTop
        return [ int(centery + (y-self._y)*-self._scale) for y in ys ]

    def toWorld(self, pixx, pixy):
        return 0, 0

    # Drawing primitives:
    def tracePoint( self, x, y, brush= Brush() ):
        pixx, pixy= self.toFrame( x, y )
        self._support.fillCircle( pixx, pixy, brush.width, brush.stroke )
        return self

    def traceLine( self, ax, ay, bx, by, brush= Brush() ):
        pixxA, pixyA= self.toFrame( ax, ay )
        pixxB, pixyB= self.toFrame( bx, by )
        self._support.traceLine( pixxA, pixyA, pixxB, pixyB, brush.stroke, brush.width)
        return self

    def traceCircle( self, x, y, radius, brush= Brush()):
        pixx, pixy= self.toFrame(x, y)
        self._support.traceCircle( pixx, pixy, radius*self._scale, brush.stroke, brush.width)
        return self

    def fillCircle( self, x, y, radius, brush= Brush()):
        pixx, pixy= self.toFrame(x, y)
        self._support.fillCircle( pixx, pixy, radius*self._scale, brush.fill )
        return self

    def drawCircle( self, x, y, radius, brush= Brush() ):
        pixx, pixy= self.toFrame( x, y )
        self._support.drawCircle( pixx, pixy, radius*self._scale, brush.fill, brush.stroke, brush.width )
        return self

    def tracePolygon( self, coordXs, coordYs, brush= Brush() ):
        self._support.tracePolygon(
            self.xListToFrame(coordXs) ,
            self.yListToFrame(coordYs) ,
            brush.stroke, brush.width
        )
        return self

    def fillPolygon( self, coordXs, coordYs, brush= Brush() ):
        self._support.fillPolygon(
            self.xListToFrame(coordXs) ,
            self.yListToFrame(coordYs) ,
            brush.fill
        )
        return self

    def drawPolygon( self, coordXs, coordYs, brush= Brush() ):
        self._support.drawPolygon(
            self.xListToFrame(coordXs) ,
            self.yListToFrame(coordYs) ,
            brush.fill, brush.stroke, brush.width
        )
        return self

    # tiledland geometry:
    def drawConvex( self, shape, brush, px=0.0, py=0.0 ):
        listxs, listys= shape.asLists(px, py)
        self.drawPolygon( listxs, listys, brush )
        return self
    
    def fillConvex( self, shape, brush, px=0.0, py=0.0 ):
        listxs, listys= shape.asLists(px, py)
        self.fillPolygon( listxs, listys, brush )
        return self

    # Writting primitives:
    def write( self, x, y, text, brush= Brush() ):
        pixx, pixy= self.toFrame(x, y)
        self._support.write( pixx, pixy,
            text, brush.stroke, self._fontSize
        )
        return self

    # Panel Control:

    # Drawing frame:
    def drawMargin(self, color=None ):
        if not color :
            color= 0x603800
        
        width= self._support.width()
        height= self._support.height()
        self._support.traceLine( 0, self._marginTop, width, self._marginTop, color, 2 )
        self._support.traceLine( self._marginLeft, 0, self._marginLeft, height, color, 2 )
        self._support.traceLine( 0, height-self._marginBottom, width, height-self._marginBottom, color, 2 )
        self._support.traceLine( width-self._marginRight, 0, width-self._marginRight, height, color, 2 )
        return self
    
    def drawFrameGrid( self, step= 1.0, color=None ):
        if not color :
            color= 0x603800

        pixX, pixY= self.toFrame( 0, 0 )
        pixStep= step*self._scale

        while pixX > pixStep :
            pixX-= pixStep
        
        while pixY > pixStep :
            pixY-= pixStep
        
        width= self._support.width()
        height= self._support.height()

        
        # Vertical
        for i in range( (int)(width/pixStep)+1 ) :
            self._support.traceLine( pixX+(pixStep*i), 10, pixX+(pixStep*i), height-10, color, 2 )
        # Horizontal
        for i in range( (int)(height/pixStep)+1 ) :
            self._support.traceLine( 10, pixY+(pixStep*i), width-10, pixY+(pixStep*i), color, 2 )
        return self

    def drawFrameAxes( self ):
        brush= Brush( 0xE26060,  0xE26060, 6 )
        self.traceLine(  0, 0, 1, 0, brush )
        brush.stroke= 0x60E260
        self.traceLine(  0, 0, 0, 1, brush )
        brush.stroke= 0x0606E2
        self.tracePoint( 0, 0, brush )
        return self

    # Control:
    def flip(self):
        ref= self._support.flip()
        self.clear()
        return ref


class ArtistBasic(Artist):
    def __init__(self, paletteTiles= _paletteTiles, paletteUnits= _paletteUnits):
        super().__init__()
        self._paletteTiles= paletteTiles
        self._paletteUnits= paletteUnits
    
    # Drawing Tild' Shaped:
    def unitBrush(self, aUnit):
        l= len(self._paletteUnits)
        return self._paletteUnits[ aUnit.owner()%l ]
        
    def drawUnit(self, aUnit):
        self.fillConvex( aUnit.projection(), self.unitBrush(aUnit) )
        return self
    
    def tagUnit(self, aUnit, text):
        if text == "" :
            return self
        minx, miny= aUnit.box().leftFloor().asTuple()
        cx, cy= aUnit.position().asTuple()
        x= minx + 0.1 * (cx - minx)
        self.write( x, cy, text, self.unitBrush(aUnit) )
        return self

    def tileBrush(self, aTile):
        l= len(self._paletteTiles)
        return self._paletteTiles[ aTile.category()%l ]
        
    def drawTile(self, aTile):
        self.drawConvex( aTile.projection(), self.tileBrush(aTile) )
        return self
    
    def tagTile(self, aTile, text):
        if text == "" :
            return self
        minx, miny= aTile.box().leftFloor().asTuple()
        x, y= aTile.position().asTuple()
        x= x+(minx-x)*2/3
        y= y+(miny-y)*2/3
        self.write( x, y, text, self.tileBrush(aTile) )
        return self

    # Artist drawing:
    def drawMosaicNetwork( self, mosaic ):
        for tile in mosaic.tiles() :
            cx, cy= tile.position().asTuple()
            self.tracePoint( cx, cy, self.tileBrush(tile) )
        for fromId, toId in mosaic.edges() :
            tileFrom= mosaic.tile( fromId )
            fromX, fromY= tileFrom.position().asTuple()
            toX, toY= mosaic.tile( toId ).position().asTuple()
            self.traceLine( fromX, fromY, toX, toY, self.tileBrush(tileFrom) )
        return self

    def drawMosaicTiles( self, mosaic):
        for tile in mosaic.tiles() :
            self.drawTile( tile )
        for tile in mosaic.tiles() :
            self.tagTile( tile, str(tile.index()) )
        return self
    
    def drawMosaicUnits( self, mosaic ):
        for tile in mosaic.tiles() :
            x, y= tile.position().asTuple()
            position= (x+0.1, y+0.1)
            for unit in tile.units() :
                self.drawUnit(unit)
                self.tagUnit(unit, unit.name())
        return self

    def drawMosaic( self, mosaic ):
        self.drawMosaicNetwork(mosaic)
        self.drawMosaicTiles(mosaic)
        self.drawMosaicUnits(mosaic)
        return self

    def drawLand( self, land, brush= Brush() ):
        self.setMargin( land.margin() )
        self.drawMosaic( land.mosaic() )
        
        # footer
        fx, fy= self._marginLeft, self._support.height() - self._marginBottom +15
        
        colors= [ 0x603800 for _ in land.footer() ]
        colors[-1]= 0x301600
        for txt, c in zip( land.footer(), colors ) :
            self.support().write( fx, fy, txt, c, self._fontSize )
            fy+= 20
        return self

# Quick functions: 
def openSVG(filePath, width, height, artistClass= ArtistBasic):
    artist= artistClass()
    return artist.init(filePath, width, height, SupportSVG)

def openPNG(filePath, width, height, artistClass= ArtistBasic):
    artist= artistClass()
    from .supportCairo import SupportPNG
    return artist.init(filePath, width, height, SupportPNG)

def openFile(filePath, width, height, artistClass= ArtistBasic):
    artist= artistClass()
    fileExtend= filePath.split(".")[-1]
    if fileExtend in ["png", "PNG"]:
        from .supportCairo import SupportPNG
        artist.init(filePath, width, height, SupportPNG)
    elif fileExtend in ["svg", "SVG"]:
        artist.init(filePath, width, height, SupportSVG)
    else :
        assert "'filePath' sould be .png or .svg" == False
    return artist

def drawUnit(aUnit, filePath="shot-tiledland.png", width= 1600, height= 1200, artistClass= ArtistBasic):
    artist= openFile(filePath, width, height, artistClass)
    

    artist.setMargin((10, 10, 10, 10))
    artist.fitBox(aUnit.box())
    artist.drawUnit(aUnit)
    artist.tagUnit(aUnit, aUnit.name())
    artist.flip()

    return artist

def drawMosaic(aMosaic, filePath="shot-tiledland.png", width= 1600, height= 1200, artistClass= ArtistBasic):
    artist= openFile(filePath, width, height, artistClass)
    
    artist.setMargin((10, 10, 10, 10))
    artist.fitBox(aMosaic.box())
    artist.drawMosaic(aMosaic)
    artist.flip()

    return artist

def drawLand(aLand, filePath="shot-tiledland.png", width= 1600, height= 1200, artistClass= ArtistBasic):
    artist= openFile(filePath, width, height, artistClass)
    
    artist.fit(aLand)
    artist.drawLand(aLand)
    artist.flip()

    return artist
