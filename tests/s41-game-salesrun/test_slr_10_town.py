import sys, hacka, tiledland as tild

"""
Test - SalesRun Games Class
"""

workdir= __file__.split('/tests/')[0]
sys.path.insert( 1, workdir )

import src.tiledland.game.salesrun as slr

"""
Test - Town
"""

refMatrix= [
    [00, 00, 00, -1, 00, 00, 00, 00, 00],
    [00, -1, 00, 00, 00, -1, 00, -1, 00],
    [00, 00, 00, -1, 00, 00, 00, -1, 00],
    [00, 00, 00, -1, 00, 00, 00, 00, 00],
    [00, -1, 00, 00, 00, -1, 00, -1, -1],
    [00, -1, 00, -1, 00, 00, 00, -1, 00],
    [00, 00, 00, 00, 00, -1, 00, 00, 00]
]

"""
    [ 1,  2,  3,   ,  4,  5,  6,  7,  8],
    [ 9,   , 10, 11, 12,   , 13,   , 14],
    [15, 16, 17,   , 18, 19, 20,   , 21],
    [22, 23, 24,   , 25, 26, 27, 28, 29],
    [30,   , 31, 32, 33,   , 34,   ,   ],
    [35,   , 36,   , 37, 38, 39,   , 40],
    [41, 42, 43, 44, 45,   , 46, 47, 48]
"""

def test_slr_town():
    town= slr.Town( "SalesTown" )
    town.initialize( tild.Mosaic().initGrid( refMatrix, 0.9, 0.1 ) )

    pablo= tild.artist.openPNG("shot-test.png", 1600, 1200)
    pablo.fit(town)
    pablo.drawLand(town)
    pablo.flip()
    
    assert town.name() == "SalesTown"
    
    assert( open( "shot-test.png", mode='rb' ).read()
        == open( "tests/refs/41.salesrun-town-00.png", mode='rb' ).read() )

    town.popProspect(11)

    pablo.drawLand(town)
    pablo.flip()

    assert( town.prospects() == [11] )
    assert( [ str(u) for u in town.tile(11).units() ] == ['P 0-1 ⌊(2.85, 4.85), (3.15, 5.15)⌉'] )

    town.popProspect(34)
    town.popProspect(11)
    town.popProspect(23)

    pablo.drawLand(town)
    pablo.flip()

    assert( town.prospects() == [11, 23, 34] )
    assert( [ str(u) for u in town.tile(11).units() ] == ['P 0-1 ⌊(2.85, 4.85), (3.15, 5.15)⌉'] )
    assert( [ str(u) for u in town.tile(23).units() ] == ['P 0-3 ⌊(0.85, 2.85), (1.15, 3.15)⌉'] )

    town.removeProspect(23)

    pablo.drawLand(town)
    pablo.flip()

    assert( town.prospects() == [11, 34] )
    assert( [ str(u) for u in town.tile(23).units() ] == [] )

    assert( open( "shot-test.png", mode='rb' ).read()
        == open( "tests/refs/41.salesrun-town-01.png", mode='rb' ).read() )

def test_slr_seller():
    town= slr.Town( "SalesTown" )
    town.initialize( tild.Mosaic().initGrid( refMatrix, 0.9, 0.1 ) )

    town.popProspect(11)
    town.popProspect(23)
    town.popProspect(34)

    pablo= tild.artist.openPNG("shot-test.png", 1600, 1200)
    pablo.fit(town)
    pablo.drawLand(town)
    pablo.flip()

    iTeam= town.createTeam([1, 1, 29])

    pablo.drawLand(town)
    pablo.flip()

    assert iTeam == 1
    assert town.interface(iTeam).numberOfUnits() == 3
    assert town.interface(iTeam).selectors() == [(1, 1), (1, 2), (29, 1)]
    assert type( town.agentUnit(iTeam, 1) ) == slr.Seller
    assert type( town.agentUnit(iTeam, 2) ) == slr.Seller

    assert( [ str(u)[:7] for u in town.tile(1).units() ]  == ['S-1 1-0', 'S-2 1-0'] )
    assert( [ str(u)[:7] for u in town.tile(29).units() ] == ['S-3 1-0'] )

    assert( open( "shot-test.png", mode='rb' ).read()
        == open( "tests/refs/41.salesrun-town-03.png", mode='rb' ).read() )

    mosaic= town.mosaic()
    print( f">>> {mosaic.neighbours(10)}" )

    assert mosaic.adjacencies(10) == [3, 11, 17]
    assert mosaic.clockDirections(10) == [12, 3, 6]
    
    assert mosaic.clockPosition(10, 0) == 10
    assert mosaic.clockPosition(10, 12) == 3
    assert mosaic.clockPosition(10, 6) == 17
    assert mosaic.clockPosition(10, 3) == 11
    assert mosaic.clockPosition(10, 9) == 10

def test_slr_acting():
    town= slr.Town( "SalesTown" )
    town.initialize( tild.Mosaic().initGrid( refMatrix, 0.9, 0.1 ) )

    town.popProspect(11)
    town.popProspect(23)
    town.popProspect(34)
    iTeam= town.createTeam([1, 1])
    
    pablo= tild.artist.openPNG("shot-test.png", 1600, 1200)
    pablo.fit(town)
    pablo.drawLand(town)
    pablo.flip()

    assert False

    """
    assert land.popSimpleActor(tild.Agent(), 1)  == 1
    assert land.popActorBody(1, 25).selector() == (25, 1)
    assert land.popSimpleActor(tild.Agent(), 7)  == 2
    assert land.popActorBody(2, 44).selector() == (44, 1)
    
    tild.drawMosaic( land.mosaic(), "shot-test.png", 800, 600 )

    print(land.body(1)) 
    assert str( land.body(1) ) == 'A-1 1-1 ⌊(-0.26, 5.7), (0.3, 6.3)⌉ |0, 0|'

    assert [ e.owner() for e in tabletop.tile(1).units() ] == [1]
    assert str(tabletop.unit(1, 1)) == 'A-1 1-1 ⌊(-0.26, 5.7), (0.3, 6.3)⌉ |0, 0|'
    assert str(tabletop.unit(1)) == 'A-1 1-1 ⌊(-0.26, 5.7), (0.3, 6.3)⌉ |0, 0|'

    assert [ e.owner() for e in tabletop.tile(2).units() ] == []
    assert [ e.owner() for e in tabletop.tile(7).units() ] == [2]
    assert [ e.owner() for e in tabletop.tile(12).units() ] == []
    assert [ e.owner() for e in tabletop.tile(25).units() ] == [1]
    assert [ e.owner() for e in tabletop.tile(44).units() ] == [2]
    
    bodyIdentifiers= [
        (b.enclave(), b.owner()) 
        for b in land.allBodies()
    ]

    print( bodyIdentifiers )
    assert bodyIdentifiers == [ (1, 1), (25, 1), (7, 2), (44, 2)]

    #moveUnit

    assert land.moveUnit( 11, 12 ) == 11
    assert land.moveUnit( 1, 6 ) == 10

    print( land.tile(10).unit() )
    assert str( land.tile(10).unit() ) == 'A-1 10-1 ⌊(-0.26, 4.7), (0.3, 5.3)⌉ |0, 0|'

    assert land.moveUnit( 44, 12 ) == False
    assert land.moveUnit( 44, 3 ) == 45
    assert land.moveUnit( 45, 12 ) == 39
    assert land.moveUnit( 39,  0 ) == 39
    assert land.moveUnit( 39,  3 ) == False
    
    pablo= tild.artist.openPNG("shot-test.png", 800, 600)
    pablo.fitBox( land.mosaic().box(), 10 )
    
    pablo.drwMap( land.mosaic() )
    pablo.flip()

    shotFile= open( "shot-test.png", mode='rb' ).read()
    refsFile= open( "tests/refs/41.salesrun-map-03.png", mode='rb' ).read()
    assert( shotFile == refsFile )


    assert land.mosaic().clockPosition( 11, 12 ) == 3
    
    """

"""
def test_long_slr_emcomber():
    # Game MoveIt:
    model= slr.Town( numberOfActors=2 )
    model.initGrid( refMatrix, 0.9, 0.1 )

    for i in range(1, 49) :
        assert model.encumber(i) == 0.0

    # Game MoveIt:
    model= slr.Town( numberOfActors=2 )
    encumber= [
        [ 25,  20,  32  ],
        [ 0.6, 0.5, 0.4 ]
    ]
    model.initGrid( refMatrix, 0.9, 0.1, encumber )

    for i in range(1, 49) :
        if i not in encumber[0] :
            assert model.encumber(i) == 0.0
    
    assert model.encumber(20) == 0.5
    assert model.encumber(25) == 0.6
    assert model.encumber(32) == 0.4

    model.popActorBody(0, 25, 1 )
    assert str( model.tile(25).unit() ) == 'A-1 25-1 ⌊(0.74, 2.7), (1.3, 3.3)⌉ |0, 0|'

    encumberCount= 0
    for i in range(10000) :
        if model.moveUnit(25, 3) == 25 :
            encumberCount+= 1
        model.teleport(26, 25)
    assert round(encumberCount/10000, 1) == 0.6

    model.teleport(25, 20)
    encumberCount= 0
    for i in range(10000) :
        if model.moveUnit(20, 6) == 20 :
            encumberCount+= 1
        model.teleport(28, 20)

    assert round(encumberCount/10000, 1) == 0.5

    model.teleport(20, 32)
    assert str( model.tile(32).unit() ) == 'A-1 32-1 ⌊(8.74, 2.7), (9.3, 3.3)⌉ |0, 0|'
    encumberCount= 0
    for i in range(10000) :
        if model.moveUnit(32, 9) == 32 :
            encumberCount+= 1
        model.teleport(31, 32)

    assert round(encumberCount/10000, 1) == 0.4
"""