import sys
workDir= __file__.split('/tests/')[0]
sys.path.insert( 1, workDir )

import src.tiledland as tild
from src.tiledland.geometry import Point, Convex
from src.tiledland.artist import _paletteTiles, _paletteUnits

# ------------------------------------------------------------------------ #
#                 T E S T   I N T E R F A C E    A R T I S T
# ------------------------------------------------------------------------ #

# Test firstAI launch
def ttest_fast_artist_box():
    shotImg= "shot-test.png"
    pablo= tild.artist.openPNG( shotImg, 100, 100 )
    
    shape= Convex().fromZipped( [(-0.5, -0.5),  (0.5, -0.5),  (0.5, 0.5),  (-0.5, 0.5)] )

    pablo.drawConvex( shape, _paletteTiles[1] )
    pablo.flip()

    assert shape.box().asList() == [-0.5, -0.5, 0.5, 0.5]

    pablo.fitBox( shape.box() )
    pablo.drawConvex( shape, _paletteTiles[1] )
    pablo.flip()

    assert pablo.scale() == 100.0
    assert pablo.camera() == (0.0, 0.0)

    pablo.fitBox( shape.box(), (10, 10, 10, 10) )
    pablo.drawConvex( shape, _paletteTiles[1] )
    pablo.flip()

    assert pablo.scale() == 80.0
    assert pablo.camera() == (0.0, 0.0)

    shape= Convex().fromZipped( [(0.5, 0.5),  (1.5, 0.5),  (1.5, 1.5),  (0.5, 1.5)] )
    assert shape.box().asList() == [0.5, 0.5, 1.5, 1.5]

    pablo.fitBox( shape.box(), (10, 10, 10, 10) )
    pablo.drawConvex( shape, _paletteTiles[1] )
    pablo.flip()

    assert pablo.scale() == 80.0
    assert pablo.camera() == (1.0, 1.0)
    assert pablo.delta() == (10, 10)

    pablo.fitBox( shape.box(), (2, 2, 18, 8) )
    pablo.drawConvex( shape, _paletteTiles[1] )
    pablo.flip()

    assert pablo.scale() == 80.0
    assert pablo.camera() == (1.0, 1.0)
    assert pablo.delta() == (8, 18)


# Test firstAI launch
def test_fast_artist_box2():
    shotImg= "shot-test.png"
    pablo= tild.artist.openPNG( shotImg, 800, 600 )
    
    pablo.setMargin((40, 190, 160, 10))
    shape= Convex().fromZipped( [(-1.0, -1.0),  (5.0, -1.0),  (5.0, 5.0),  (-1.0, 5.0)] )
    pablo.fitBox( shape.box())

    pablo.drawMargin()
    pablo.flip()

    assert( open( "shot-test.png", mode='rb' ).read()
        == open( "tests/refs/02.05-boxing-00.png", mode='rb' ).read() )
    
    assert pablo.margin() == (40, 190, 160, 10)
    assert pablo.frameWidth() == 600
    assert pablo.frameHeight() == 400

    pablo.drawMargin()
    pablo.drawConvex( shape, _paletteTiles[1] )
    pablo.drawFrameAxes()
    pablo.flip()

    cx, cy= pablo.camera()
    assert round(pablo.scale(), 2) == 66.67
    assert (round(cx, 2), round(cy, 2)) == (2.0, 2.0)

    print( f"center> {(round(cx, 2), round(cy, 2))} in  {pablo.toFrame(cx, cy)}" )

    assert( open( "shot-test.png", mode='rb' ).read()
        == open( "tests/refs/02.05-boxing-01.png", mode='rb' ).read() )
    
