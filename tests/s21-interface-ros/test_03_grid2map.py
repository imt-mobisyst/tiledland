# HackaGames UnitTest - `pytest`
import sys, re, yaml, msgpack
from PIL import Image
sys.path.insert( 1, __file__.split('tests')[0] )

import src.tiledland as tild
from src.tiledland.geometry import Point, Box, Convex, Grid
from src.tiledland import Agent, Tile, Mosaic

# ------------------------------------------------------------------------ #
#         T E S T   T I L E D L A N D - G R I D   T O   M A P
# ------------------------------------------------------------------------ #
from src.tiledland.interface import ros

def test_long_gridmap_loadSmallTabletop():
    gridmap= ros.GridMap().load( "tests/rsc", "small-map.yaml" )
    grid= gridmap.asGrid()

    assert gridmap.resolution() == 0.1

    convexes= grid.makeConvexes(0, 8)
    tild.drawMosaic( tild.Mosaic().fromShapes(convexes) )
    assert len(convexes) == 17
    
    tabletop= tild.Mosaic().fromGridConvexes( grid, 2.0, pixelValues=[Grid.STATE_FREE] )

    tild.drawMosaic(tabletop)

    shotImg= "shot-test.svg"
    pablo= tild.artist.openSVG(shotImg, 800, 600)
    pablo.fit(tabletop)

    tild.drawMosaic(tabletop)

    pablo.drawMosaic(tabletop)
    pablo.flip()

    shotFile= open( shotImg ) 
    refsFile= open( "tests/refs/21.03-small-01.svg" ) 
    for lineShot, lineRef in zip( shotFile, refsFile ):
        assert( lineShot == lineRef )

    tabletop= tild.Mosaic().fromGridConvexes( grid, 2.0 )

    tild.drawMosaic(tabletop)
    
    pablo.drawMosaic(tabletop)
    pablo.flip()

    shotFile= open( shotImg ) 
    refsFile= open( "tests/refs/21.03-small-02.svg" )
    for lineShot, lineRef in zip( shotFile, refsFile ):
        assert( lineShot == lineRef )

def test_long_gridmap_loadLargeTabletop():
    gridmap= ros.GridMap().load( "tests/rsc", "large-clean-map.yaml" )
    grid= gridmap.asGrid()

    assert gridmap.resolution() == 0.1

    shotImg= "shot-test.svg"
    pablo= tild.artist.openSVG(shotImg, 800, 600)

    tabletop= tild.Mosaic().fromGridConvexes( grid, 2.0, pixelValues=[Grid.STATE_FREE] )

    tild.drawMosaic(tabletop)

    pablo.fit(tabletop)
    pablo.drawMosaic(tabletop)
    pablo.flip()

    shotFile= open( shotImg ) 
    refsFile= open( "tests/refs/21.03-large-01.svg" ) 
    for lineShot, lineRef in zip( shotFile, refsFile ):
        assert( lineShot == lineRef )

    tabletop= tild.Mosaic().fromGridConvexes( grid, 2.0 )
    
    tild.drawMosaic(tabletop)
    
    pablo.fit(tabletop)
    pablo.drawMosaic(tabletop)
    pablo.flip()

    shotFile= open( shotImg ) 
    refsFile= open( "tests/refs/21.03-large-02.svg" ) 
    for lineShot, lineRef in zip( shotFile, refsFile ):
        assert( lineShot == lineRef )

def test_gridmap_rosGridMap_webots():
    gridmap= Grid()

    # Lecture du fichier binaire
    with open("tests/rsc/webots-grid.mpk", "rb") as f:
        buf = f.read()
        rosOccupGrid= msgpack.unpackb(buf, raw=False)

    width, height= rosOccupGrid['width'], rosOccupGrid['height'] 
    grid= rosOccupGrid['grid']
    
    resolution= rosOccupGrid['resolution']
    pos_x= rosOccupGrid['pos_x']
    pos_y= rosOccupGrid['pos_y']

    assert [width, height, resolution, pos_x, pos_y] == [ 103, 162, 0.05, -1.4355376215141014, -3.1116143188991185 ]
    
    img = Image.new("RGB", (width, height))
    for y in range(height):
        for x in range(width):
            value= grid[y][x]
            if value == 0 :
                img.putpixel( (x, y), (255,255,255) )
            elif value == 100 :
                img.putpixel( (x, y), (0,0,0) )
            else :
                img.putpixel( (x, y), (127,127,127) )

    # Sauvegarde en PNG
    img.save("shot-test.png", format="PNG")

    shotFile= open( "shot-test.png", mode='rb' ).read()
    refsFile= open( "tests/refs/21.03-webots-01.png", mode='rb' ).read()
    assert( shotFile == refsFile )

    # Test msgpack :

    # Sérialisation -> écriture fichier binaire
    with open("shot-webots-grid.mpk", "wb") as f:
        packed = msgpack.packb(rosOccupGrid, use_bin_type=True)
        f.write(packed)
    print(f"Sérialisé ({len(packed)} octets)")

    # Désérialisation -> lecture fichier binaire
    with open("shot-webots-grid.mpk", "rb") as f:
        buf = f.read()
        dico2 = msgpack.unpackb(buf, raw=False)
    
    dico2str= str(dico2)
    print("Désérialisé :", dico2str[:512], "...")

    assert rosOccupGrid == dico2

    gridmap= ros.transformOccupTabletop( grid, (pos_x, pos_y), resolution )

    assert gridmap.resolution() == 0.05
    assert gridmap.bottomleft().asTuple() == (-1.4355376215141014, -3.1116143188991185)
    assert gridmap.dimention() == (103, 162)

    shotImg= "shot-test.svg"
    pablo= tild.artist.openSVG(shotImg, 800, 600)

    tabletop= tild.Mosaic().fromGridConvexes( gridmap, 2.0, pixelValues=[Grid.STATE_FREE, Grid.STATE_OCCUPIED] )
    pablo.fit(tabletop)
    pablo.drawMosaic(tabletop)
    pablo.flip()

    shotFile= open( shotImg ) 
    refsFile= open( "tests/refs/21.03-webots-map.svg" ) 
    for lineShot, lineRef in zip( shotFile, refsFile ):
        assert( lineShot == lineRef )

    for tile in tabletop.tiles() :
        print( tile )
    