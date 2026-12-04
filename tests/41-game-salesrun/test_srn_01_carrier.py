import sys, hacka, tiledland as tild

"""
Test - SalesRun Games Class
"""

workdir= __file__.split('/tests/')[0]
sys.path.insert( 1, workdir )

import src.tiledland.game.salesrun as srn

"""
Test - Carrier
"""

def test_srn_fast_initCarrier():
    carrier= srn.Carrier()
    assert str(carrier) == "Car 0-0 ⌊(-0.26, -0.3), (0.3, 0.3)⌉ |0, 0|"
