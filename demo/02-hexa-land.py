#!env python3
import tiledland as tild
import time 

# Create a new Land:
land= tild.Land()
land.mosaic().initHexa(
    [[0, 0, 0, -1, 0, 0, 0, 0],     #   -1   : means no cell at this selector
    [0, -1, 0, 0, 0, -1, 0, 0],     #  0 - n : give the group identifier of the cell to create.
    [0, 0, 0, -1, 0, 0, 0, 0],      #  
    [0, 0, 0, -1, 0, 0, 0, 0],      #  
    [-1, -1, 0, 0, 0, -1, -1, -1]]  #
)
bankOfUnits= tild.listOfArrowTipUnits( 
    [0.7, 0.4, 0.4,  0.2,   0.8, 0.6],
    [0.0, 0.0, 3.14, -1.57, 0.8, -2.6],
    ["x", "A", "B",  "C",   "D", "E"] )

land.appendAgent( tild.Agent(), 3, bankOfUnits[1])
land.appendAgent( tild.Agent(), 10, bankOfUnits[2] )
land.appendAgent( tild.Agent(), 12, bankOfUnits[3] )
land.appendAgent( tild.Agent(), 26, bankOfUnits[4] )

# Create an artist to render this tabletop:
artist= tild.artist.openPNG( "shot-demo.png", 800, 600 )
artist.fit(land)
artist.drawMosaic( land.mosaic() )
artist.flip() # Uptate the support and return to a blanc page.

print( f"You can open now the './{artist.support().filePath()}' file." )

time.sleep(0.5)
