"""Finite controls for weighing the newest-string replies."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from unittest import TestCase

from string_cuts import ROOT, cuts, report, runs, width


class StringCuts(TestCase):
    def test_first(self):
        out = StringIO()
        with redirect_stdout(out):
            report()
        self.assertEqual(out.getvalue(), (ROOT/'reports/string-cuts/first.txt').read_text())

    def test_lost_receipt(self):
        # An unknown first reply can still move the total after all later tests.
        for n in (2, 11, 100):
            a = (0,) + (1,)*(n-1)
            b = (1,) + (0,)*(n-1)
            self.assertEqual(cuts(b) - (cuts(a) + width(n)), F(14, 16))
            self.assertGreater(cuts(b) - cuts(a), width(n))
            # With unweighted bits, every position can be wrong.
            self.assertEqual(sum(x != y for x,y in zip(a,b)), n)

    def test_partial_run(self):
        start = (1, 0, 0, 0)
        self.assertEqual(runs(start), runs(start+(0,)*100))
        self.assertEqual(runs(start+(1,))-runs(start), 15*width(5))
        self.assertEqual(runs(start+(1,1)), runs(start)+width(4)-width(6))
        self.assertEqual(cuts(()), 0)
