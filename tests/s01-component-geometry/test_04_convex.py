# HackaGames UnitTest - `pytest`
import sys
sys.path.insert( 1, __file__.split('tests')[0] )

import src.tiledland.geometry as tigeo

# ------------------------------------------------------------------------ #
#         T E S T   T I L E D L A N D - C O M P O N E N T
# ------------------------------------------------------------------------ #

def test_fast_Convex_init():
    convex= tigeo.Convex()

    print( convex.asZipped() )
    assert convex.asZipped() == []
    
def test_fast_Convex_initSquare():
    convex= tigeo.convex.createSquare(1.0)

    print( convex.asZipped() )
    assert convex.asZipped() == [(-0.5, -0.5), (-0.5, 0.5), (0.5, 0.5), (0.5, -0.5)]
    
    convex= tigeo.convex.createSquare( 42.0 )
    assert convex.asZipped() == [(-21.0, -21.0), (-21.0, 21.0), (21.0, 21.0), (21.0, -21.0)]

    convex= tigeo.convex.createSquare( 2.0 )
    assert convex.asZipped() == [(-1.0, -1.0), (-1.0, 1.0), (1.0, 1.0), (1.0, -1.0)]

def test_fast_Convex_transformSqure():
    convex= tigeo.convex.createSquare(2.0)
    
    assert convex.center() == tigeo.Point(0.0, 0.0)
    assert round( convex.radius(), 4 ) == 1.4142

    env= [ ( round(x, 2), round(y, 2) ) for x, y in convex.asZipped() ]
    print( env )
    assert env == [(-1.0, -1.0), (-1.0, 1.0), (1.0, 1.0), (1.0, -1.0)]

    convex.translate( tigeo.Point(-0.5, 0.3) )    
    print( f"{convex.center()} == {tigeo.Point(-0.5, 0.3)}" )
    assert convex.center().round(1) == tigeo.Point(-0.5, 0.3)
    
    env= [ ( round(x, 2), round(y, 2) ) for x, y in convex.asZipped() ]
    print( env )
    assert env == [(-1.5, -0.7), (-1.5, 1.3), (0.5, 1.3), (0.5, -0.7)]
    
    toZero= convex.center().negative().round(1)
    print( f"{toZero} == {tigeo.Point(0.5, -0.3)}" )
    assert toZero == tigeo.Point(0.5, -0.3)

    convex.translate( toZero )    
    print( f"{convex.center()} == {tigeo.Point(0.0, 0.0)}" )
    assert convex.center() == tigeo.Point(0.0, 0.0)

    env= [ ( round(x, 2), round(y, 2) ) for x, y in convex.asZipped() ]
    print( env )
    assert env == [(-1.0, -1.0), (-1.0, 1.0), (1.0, 1.0), (1.0, -1.0)]


def test_fast_Convex_initRegular():
    convex= tigeo.convex.createRegular( 20.0, 6 )
    assert len(convex.asZipped()) == 6
    env= [ ( round(x, 2), round(y, 2) ) for x, y in convex.asZipped() ]
    print( env )
    assert env == [(-8.66, -5.0), (-8.66, 5.0), (-0.0, 10.0), (8.66, 5.0), (8.66, -5.0), (0.0, -10.0)]
    
    box= convex.box()
    box.round(2)

    assert box.asList() == [-8.66, -10.0, 8.66, 10.0]
    assert box.asZip() == [ (-8.66, -10.0), (8.66, 10.0) ]

    convex=  tigeo.convex.createRegular(0.7, 6)
    env= [ ( round(x, 2), round(y, 2) ) for x, y in convex.asZipped() ]
    print( env )
    assert env == [(-0.3, -0.18), (-0.3, 0.17), (-0.0, 0.35), (0.3, 0.18), (0.3, -0.17), (0.0, -0.35)]
    
def test_fast_Convex_forcePoint():
    convex= tigeo.Convex().forcePoints([
        tigeo.Point(-0.4, 0.6), tigeo.Point(0.2, 0.8), tigeo.Point(0.6, -0.6), tigeo.Point(-0.5, -0.5)
    ])
    
    print( convex.asZipped() )
    assert convex.asZipped() == [(-0.4, 0.6), (0.2, 0.8), (0.6, -0.6), (-0.5, -0.5)]

def test_fast_Convex_str():
    convex= tigeo.convex.createSquare(10.0)
    print(f">>> {convex}")
    assert str(convex) == "Convex 4[(-5.0, -5.0), (5.0, 5.0)]"
    
    convex= tigeo.convex.createRegular( 20.0, 6 )
    print(f">>> {convex}")
    assert str(convex) == "Convex 6[(-8.66, -10.0), (8.66, 10.0)]"

def test_fast_Convex_hacka():
    convex= tigeo.convex.createSquare( 10.0 )
    tree= convex.asDataTree()

    assert tree.label() == "Convex"
    assert tree.digits() == []
    assert tree.values() == [-5.0, -5.0, -5.0, 5.0, 5.0, 5.0, 5.0, -5.0]
    assert tree.children() == []

    convexBis= tigeo.Convex()
    assert convexBis.asZipped() == []

    convexBis.fromDataTree( convex.asDataTree() )
    assert convexBis.asZipped() == [(-5.0, -5.0), (-5.0, 5.0), (5.0, 5.0), (5.0, -5.0)]

def test_fast_Convex_DataTreeCopy():
    convex= tigeo.convex.createSquare(0.9)
    assert convex.asZipped() == [(-0.45, -0.45), (-0.45, 0.45), (0.45, 0.45), (0.45, -0.45)]
    
    convexBis= convex.copy()
    assert convexBis.asZipped() == [(-0.45, -0.45), (-0.45, 0.45), (0.45, 0.45), (0.45, -0.45)]

def test_fast_Convex_convex():
    print( f"Go convex ..." )
    convex= tigeo.convex.createSquare(0.9)
    assert convex.asZipped() == [(-0.45, -0.45), (-0.45, 0.45), (0.45, 0.45), (0.45, -0.45)]

    assert not (tigeo.Point(0.45, 0.45)-tigeo.Point(-0.45, 0.45)).isCounterClockwise(tigeo.Point(-0.45, -0.45)-tigeo.Point(-0.45, 0.45))

    removed= convex.makeConvex()

    assert removed == []
    assert convex.asZipped() == [(-0.45, -0.45), (-0.45, 0.45), (0.45, 0.45), (0.45, -0.45)]
    
    convex= tigeo.Convex().forcePoints([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(4.5, 3.0),
        tigeo.Point(6.0, 0.5),
        tigeo.Point(1.5, 4.0),
        tigeo.Point(4.5, 4.5),
        tigeo.Point(2.5, 2.0)
    ])

    removed= convex.makeConvex()
    removed= [ (p.x(), p.y()) for p in removed ]
    print( f"Convex : {convex.asZipped()}" )
    assert convex.asZipped() == [(1.0, 1.0), (1.5, 4.0), (4.5, 4.5), (6.0, 0.5)]
    assert removed == [(2.5, 2.0), (4.5, 3.0)]

def test_fast_Convex_fromCoord():
    convex= tigeo.Convex().fromZipped([(-0.4, 0.6), (0.2, 0.8), (0.6, -0.6), (-0.5, -0.5)])
    
    print( convex.asLists() )
    assert convex.asLists() == ([-0.5, -0.4, 0.2, 0.6], [-0.5, 0.6, 0.8, -0.6])

    convex= tigeo.Convex().fromLists(
        [-0.4, 0.2, 0.6, -0.5],
        [0.6, 0.8, -0.6, -0.5]
    )
    print( convex.asZipped() )
    assert convex.asZipped() == [(-0.5, -0.5), (-0.4, 0.6), (0.2, 0.8), (0.6, -0.6)]

def test_fast_convex_distance():
    convex= tigeo.Convex([
        tigeo.Point(5.0, 1.0),
        tigeo.Point(5.0, 4.0),
        tigeo.Point(12.0, 4.5)
    ])
    p= tigeo.Point(3.0, 2.5)
    distance= round( convex.distancePoint(p), 3 )
    assert distance == 2.0

    convex= tigeo.Convex([
        tigeo.Point(8.0, 1.0),
        tigeo.Point(5.0, 2.5),
        tigeo.Point(8.5, 4.5)
    ])
    p= tigeo.Point(3.0, 2.5)
    distance= round( convex.distancePoint(p), 3 )
    assert distance == 2.0

    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(1.5, 4.0),
        tigeo.Point(4.5, 4.5),
        tigeo.Point(6.0, 0.5)
    ])
    p= tigeo.Point(0.0, 0.0)
    distance= round( convex.distancePoint(p), 3 )
    assert distance == 1.414

    p= tigeo.Point(4.5, 3.0)
    distance= round( convex.distancePoint(p), 3 )
    assert distance == 0.527

    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])

    assert round( convex.distancePoint( tigeo.Point(1.0, 1.0) ), 3 ) == 0.00
    assert round( convex.distancePoint( tigeo.Point(0.0, 1.0) ), 3 ) == 1.00
    assert round( convex.distancePoint( tigeo.Point(1.0, 5.5) ), 3 ) == 3.363
    assert round( convex.distancePoint( tigeo.Point(4.4, 2.5) ), 3 ) == 1.138

    assert round( convex.distanceLine( tigeo.Line(tigeo.Point(1.0, 1.0), tigeo.Point(0.0, 0.0))), 3 ) == 0.00
    assert round( convex.distanceLine( tigeo.Line(tigeo.Point(0.0, 1.0), tigeo.Point(0.0, 0.0))), 3 ) == 1.00
    assert round( convex.distanceLine( tigeo.Line(tigeo.Point(1.0, 5.5), tigeo.Point(-3.0, 4.0))), 3 ) == 3.363
    assert round( convex.distanceLine( tigeo.Line(tigeo.Point(4.4, 2.5), tigeo.Point(0.0, 0.0))), 3 ) == 0.375

    assert round( convex.distance( tigeo.Convex([
            tigeo.Point(7.0, 0.5), tigeo.Point(12.5, 5.0), tigeo.Point(13.0, 0.5)
            ])
        ), 3 ) == 1.0
    assert round( convex.distance( tigeo.Convex([
            tigeo.Point(6.0, 0.5), tigeo.Point(12.5, 5.0), tigeo.Point(13.0, 0.5)
            ])
        ), 3 ) == 0.0
    assert round( convex.distance( tigeo.Convex([
            tigeo.Point(4.5, 2.5), tigeo.Point(12.5, 5.0), tigeo.Point(13.0, 0.5)
            ])
        ), 3 ) == 0.0
    
    assert round( convex.distance( tigeo.Convex([
            tigeo.Point(1.0, 2.0), tigeo.Point(1.0, 5.5), tigeo.Point(4.5, 5.0)
            ])
        ), 3 ) == 0.664
    
    
def test_fast_box_colision():
    b= tigeo.Box( [tigeo.Point(3, 0.5), tigeo.Point(7, 3.5)] )

    assert not b.isColliding( tigeo.Box([tigeo.Point(1, 1.5), tigeo.Point(2, 5)]) )
    assert b.isColliding( tigeo.Box([tigeo.Point(1.5, 1), tigeo.Point(5, 4.5)]) )
    assert b.isColliding( tigeo.Box([tigeo.Point(3.5, 1.0), tigeo.Point(4.5, 2)]) )

    assert not b.isIncluding( tigeo.Box([tigeo.Point(1, 1.5), tigeo.Point(2, 5)]) )
    assert not b.isIncluding( tigeo.Box([tigeo.Point(1.5, 1), tigeo.Point(5, 4.5)]) )
    assert b.isIncluding( tigeo.Box([tigeo.Point(3.5, 1.0), tigeo.Point(4.5, 2)]) )

def test_fast_convex_inclusion():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(6.0, 11.0),
        tigeo.Point(10.0, 1.5)
    ])
    
    assert not convex.isIncludingPoint( tigeo.Point(0.0, 0.0) )
    assert convex.isIncludingPoint( tigeo.Point(4.5, 3.0) )

    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    assert not convex.isIncludingPoint( tigeo.Point(0.0, 0.0) )
    assert not convex.isIncludingPoint( tigeo.Point(2.0, 3.0) )
    assert convex.isIncludingPoint( tigeo.Point(1.0, 1.0) )
    assert convex.isIncludingPoint( tigeo.Point(4.0, 2.0) )

    assert not convex.isIncludingLine( tigeo.Line( tigeo.Point(2.0, 3.0), tigeo.Point(0.0, 0.0) ))
    assert not convex.isIncludingLine( tigeo.Line( tigeo.Point(2.0, 3.0), tigeo.Point(1.0, 1.0) ))
    assert convex.isIncludingLine( tigeo.Line( tigeo.Point(1.0, 1.0), tigeo.Point(4.0, 2.0) ))

def test_fast_convex_colision():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])

    assert not convex.isCollidingLine( tigeo.Line( tigeo.Point(0.0, 0.0), tigeo.Point(0.0, 4.0) ))
    assert not convex.isCollidingLine( tigeo.Line( tigeo.Point(2.0, 3.0), tigeo.Point(3.5, 4.5) ))
    assert convex.isCollidingLine( tigeo.Line( tigeo.Point(2.0, 3.0), tigeo.Point(4, 2) ))
    assert convex.isCollidingLine( tigeo.Line( tigeo.Point(2.0, 3.0), tigeo.Point(7, 4) ))

    assert not convex.isColliding(  tigeo.Convex([
        tigeo.Point(7.0, 1.0), tigeo.Point(12.5, 5.0), tigeo.Point(13.0, 0.5)
    ]) )
    assert not convex.isColliding(  tigeo.Convex([
        tigeo.Point(1.0, 2.0), tigeo.Point(4, 5), tigeo.Point(0.5, 5.5)
    ]) )
    assert convex.isColliding(  tigeo.Convex([
        tigeo.Point(1.0, 2.0), tigeo.Point(4, 5), tigeo.Point(5, 2.5)
    ]) )
    assert convex.isColliding(  tigeo.Convex([
        tigeo.Point(1.0, 2.0), tigeo.Point(4, 5), tigeo.Point(5, 2.5)
    ]) )
    assert convex.isColliding(  tigeo.Convex([
        tigeo.Point(1.0, 2.0), tigeo.Point(4, 5), tigeo.Point(8, 3)
    ]) )
    assert convex.isColliding(  tigeo.Convex([
        tigeo.Point(1.0, 1.0), tigeo.Point(5.5, 5.0), tigeo.Point(6.0, 0.5)
    ]) )

def test_fast_convex_mergeFull():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(6.5, 5.0),
        tigeo.Point(9.0, 4.5),
        tigeo.Point(8.5, 1.5)
    ])

    removed= convex.merge(convbis)

    print( convex.asZipped() )
    assert convex.asZipped() == [
        (1.0, 1.0), (5.5, 5.0),
        (6.5, 5.0), (9.0, 4.5), (8.5, 1.5),
        (6.0, 0.5)
    ]
    assert removed == []

def test_fast_convex_mergeFull():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(6.5, 5.0),
        tigeo.Point(9.0, 4.5),
        tigeo.Point(8.5, 1.5)
    ])

    removed= convex.merge(convbis)

    print( convex.asZipped() )
    assert convex.asZipped() == [
        (1.0, 1.0), (5.5, 5.0),
        (6.5, 5.0), (9.0, 4.5), (8.5, 1.5),
        (6.0, 0.5)
    ]
    assert removed == []

def test_fast_convex_merge2():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(6.5, 3.0),
        tigeo.Point(9.0, 4.5),
        tigeo.Point(8.5, 1.5)
    ])

    removed= tigeo.convex.merge(convbis)

    print( convex.asZipped() )
    assert convex.asZipped() == [
        (1.0, 1.0), (5.5, 5.0),
        (9.0, 4.5), (8.5, 1.5),
        (6.0, 0.5)
    ]
    assert [(p.x(), p.y()) for p in removed] == [(6.5, 3.0)]

def test_fast_convex_mergeFull():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(6.5, 5.0),
        tigeo.Point(9.0, 4.5),
        tigeo.Point(8.5, 1.5)
    ])

    removed= convex.merge(convbis)

    print( convex.asZipped() )
    assert convex.asZipped() == [
        (1.0, 1.0), (5.5, 5.0),
        (6.5, 5.0), (9.0, 4.5), (8.5, 1.5),
        (6.0, 0.5)
    ]
    assert removed == []

def test_fast_convex_merge2():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(4.5, 2.5),
        tigeo.Point(9.0, 4.5),
        tigeo.Point(8.5, 1.5)
    ])

    removed= convex.merge(convbis)

    print( convex.asZipped() )
    assert convex.asZipped() == [
        (1.0, 1.0), (5.5, 5.0),
        (9.0, 4.5), (8.5, 1.5),
        (6.0, 0.5)
    ]
    assert [(p.x(), p.y()) for p in removed] == [(4.5, 2.5)]

def test_fast_convex_mergeInside():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(4.5, 2.5),
        tigeo.Point(9.0, 4.5),
        tigeo.Point(8.5, 1.5)
    ])

    removed= convex.merge(convbis)

    print( convex.asZipped() )
    assert convex.asZipped() == [
        (1.0, 1.0), (5.5, 5.0),
        (9.0, 4.5), (8.5, 1.5),
        (6.0, 0.5)
    ]
    assert [(p.x(), p.y()) for p in removed] == [(4.5, 2.5)]

def test_fast_convex_mergeInsideBis():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(4.5, 2.5),
        tigeo.Point(9.0, 4.5),
        tigeo.Point(8.5, 1.5)
    ])

    # Merge :
    
    removed= convbis.merge(convex)

    print( convbis.asZipped() )
    
    assert [(p.x(), p.y()) for p in removed] == [(4.5, 2.5)]

    assert convbis.asZipped() == [
        (1.0, 1.0), (5.5, 5.0),
        (9.0, 4.5), (8.5, 1.5),
        (6.0, 0.5)
    ]


def test_fast_convex_mergeOnlyOne():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(6.0, 4.5),
        tigeo.Point(8.0, 5.5),
        tigeo.Point(6.5, 3.0)
    ])

    print("\nAnd merge ..." )
    removed= convbis.merge(convex)

    print( convbis.asZipped() )
    assert convbis.asZipped() == [
        (1.0, 1.0), (5.5, 5.0),
        (8.0, 5.5), (6.0, 0.5)
    ]
    assert ( [(p.x(), p.y()) for p in removed]
            == [(6.0, 4.5), (6.5, 3.0)] )


def test_fast_convex_mergeNoOne():
    convex= tigeo.Convex([
        tigeo.Point(1.0, 1.0),
        tigeo.Point(5.5, 5.0),
        tigeo.Point(6.0, 0.5)
    ])
    
    convbis= tigeo.Convex([
        tigeo.Point(3.0, 1.5),
        tigeo.Point(4.5, 2.5),
        tigeo.Point(5.0, 1.0)
    ])

    removed= convbis.merge(convex)

    print( convbis.asZipped() )
    assert convbis.asZipped() == [
        (1.0, 1.0), (5.5, 5.0), (6.0, 0.5)
    ]
    assert( [(p.x(), p.y()) for p in removed]
           == [(4.5, 2.5), (5.0, 1.0), (3.0, 1.5)] )

    for p, ref in zip( removed, [1.204, 0.398, 0.697] ) :
        dist= convbis.distancePoint(p)
        assert round(dist, 3) == ref

def test_fast_Convex_merge() :

    conv1= tigeo.Convex([
        tigeo.Point(5, 0.5), tigeo.Point(5, 3),
        tigeo.Point(5.5, 3), tigeo.Point(5.5, 0.5)
    ])
    conv2= tigeo.Convex([
        tigeo.Point(6, 1), tigeo.Point(6, 3),
        tigeo.Point(6.5, 3), tigeo.Point(6.5, 1)
    ])
    merged= conv1.copy()
    removed= merged.merge(conv2)
    removed= [(p.x(), p.y()) for p in removed]
    print(f"Removed: {removed}")

    points= [ (round(x, 2), round(y, 2)) for x, y in  merged.asZipped()]
    print( f"{points}" )

    assert (6, 1) in removed 
    assert (6.5, 1) in points 
    assert (6.5, 3) in points 
    
    pRemov= tigeo.Point(6, 1)
    refDist= tigeo.Line( tigeo.Point(5.5, 0.5), tigeo.Point(6.5, 1) ).distancePoint( pRemov )
    print( f"{merged.distancePoint( pRemov )} VS {refDist}" )
    assert round(merged.distancePoint( pRemov ), 4) == round(refDist, 4)

