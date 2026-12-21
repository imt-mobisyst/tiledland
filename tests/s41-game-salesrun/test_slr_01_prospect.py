import sys

import tiledland as tild

"""
Test - SalesRun Prospect Unit
"""

workdir = __file__.split('/tests/')[0]
sys.path.insert(1, workdir)

import src.tiledland.game.salesrun as slr


def test_slr_fast_initProspect():
    prospect = slr.Prospect(owner=2, category=3, index=4)

    assert isinstance(prospect, tild.Unit)
    assert prospect.name() == "Prospect"
    assert prospect.owner() == 2
    assert prospect.category() == 3
    assert prospect.index() == 4
    assert prospect.position().asTuple() == (0.0, 0.0)
    assert prospect.orientation() == 0.0
    assert prospect.isValidShaped()


def test_slr_fast_copyProspect():
    prospect = slr.Prospect(index=4)
    copied = prospect.copy()

    assert isinstance(copied, slr.Prospect)
    assert copied is not prospect
    assert copied.name() == prospect.name()
    assert copied.index() == prospect.index()
    assert copied.projection().points() == prospect.projection().points()
