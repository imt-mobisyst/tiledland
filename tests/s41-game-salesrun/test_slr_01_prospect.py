import sys

import tiledland as tild

"""
Test - SalesRun Prospect Unit
"""

workdir = __file__.split('/tests/')[0]
sys.path.insert(1, workdir)

import src.tiledland.game.salesrun as slr

def test_slr_fast_initProspect():
    prospect = slr.Prospect(1.0)
    assert isinstance(prospect, slr.Prospect)
    assert isinstance(prospect, tild.Unit)
    assert prospect.name() == "P"
    assert prospect.category() == 0
    assert prospect.position().asTuple() == (0.0, 0.0)
    assert prospect.orientation() == 0.0
    assert prospect.isValidShaped()
