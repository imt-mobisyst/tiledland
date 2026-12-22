import sys, hacka, tiledland as tild

"""
Test - SalesRun Games Class
"""

workdir= __file__.split('/tests/')[0]
sys.path.insert( 1, workdir )

import src.tiledland.game.salesrun as slr

"""
Test - Seller
"""

def test_slr_fast_initSeller():
    seller= slr.Seller(1.0)
    assert str(seller) == "S 0-0 ⌊(-0.43, -0.5), (0.5, 0.5)⌉"
