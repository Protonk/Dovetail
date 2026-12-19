"""Check the three area calculations without relying on the floating screens."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import groupby
from math import factorial
from unittest import TestCase

import area
import area_order
from all_cuts import series
from unsigned import NOTES


class Areas(TestCase):
    def check_switch(self, cells, stop):
        edge = 1
        for label, lo, hi, margin in cells:
            self.assertEqual(lo, edge)
            self.assertGreater(hi, lo)
            self.assertGreater(margin, 0)
            edge = hi
        self.assertEqual(edge, stop)
        self.assertEqual([k for k,_ in groupby(cells, key=lambda c:c[0])],
                         ["decreasing", "negative", "increasing", "positive"])
        rising = [c for c in cells if c[0] == "increasing"]
        return rising[0][1], rising[-1][2]

    def test_odd_and_even(self):
        with redirect_stdout(StringIO()) as output:
            records = area.run()
        self.assertEqual(output.getvalue(), (NOTES/"area-run.txt").read_text())
        self.assertEqual(self.check_switch(records[5077],32), (12,F(49,4)))
        base, units, (lo,hi) = records[62947]
        self.assertLess(self.check_switch(units,625)[1], self.check_switch(base,125)[0])
        self.assertTrue(F(1958,1000) < lo < hi < F(2216,1000))

    def test_order(self):
        with redirect_stdout(StringIO()) as output:
            base, units, (lo,hi) = area_order.run()
        self.assertEqual(output.getvalue(), (NOTES/"area-order-run.txt").read_text())
        # Each root lies strictly inside its increasing block. Shared
        # boundary is already positive for T and negative for F.
        first = self.check_switch(base,500)
        last = self.check_switch(units,2500)
        self.assertEqual(first, (F(425,16), F(875,32)))
        self.assertEqual(last, (F(875,32), F(225,8)))
        self.assertTrue(F(3129,1000) < lo < hi < F(37,10))

    def test_independence(self):
        for model, factors, pts in [(area.ODD, (5077,), area.THREE),
                                    (area.EVEN, (19,3313), area.TWO),
                                    (area_order.MODEL, (1712213,), area_order.POINTS)]:
            with redirect_stdout(StringIO()):
                cubic,n,_,_,_ = area.local(model,factors)
            _, masks = area.independence(model,(pts[0],pts[0]),cubic,n)
            self.assertIsNone(masks[2])  # the sum of the repeated point is a double

    def test_density_derivative(self):
        # Check the minus sign by bracketing the exact derivative of
        # exp(-t)-3 exp(-2t) at three points by alternating polynomials.
        cs = [0,1,-3]+[0]*80
        a,b = F(1,2), F(33,64)
        (p,q),(l,h) = series(cs,a,b,derivative=True)
        self.assertLess(q, 0)
        self.assertLess(h, 0)
        for t in (a,(a+b)/2,b):
            lo = sum((-t)**j/factorial(j) for j in range(24))
            hi = lo+t**24/factorial(24)
            self.assertLessEqual(p, lo-3*hi**2)
            self.assertGreaterEqual(q, hi-3*lo**2)
            self.assertLessEqual(-h, 6*lo**2-hi)
            self.assertGreaterEqual(-l, 6*hi**2-lo)
        self.assertLess(2*((1-F(1,6))**(-2)-1), 1)

    def test_lower_moment_matters(self):
        # Two signed masses on either side of r=2. The pivoted cubic is
        # positive in all three cases. Only once is the first moment zero.
        for mass, target in ((2,1), (3,0), (4,-1)):
            first, third = -mass+3, -mass+27
            self.assertEqual(first, target)
            self.assertGreater(third-4*first, 0)
