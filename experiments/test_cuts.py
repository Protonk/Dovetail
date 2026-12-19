"""Replay the two cut calculations and check the sign certificates."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import groupby
from math import factorial
from unittest import TestCase

import all_cuts
import first_cut
import four
import row
from unsigned import NOTES


class Cuts(TestCase):
    def test_samples(self):
        with redirect_stdout(StringIO()) as buf:
            data = first_cut.run()
        self.assertEqual(buf.getvalue(), (NOTES/"first-cut-run.txt").read_text())
        for n, cuts in data.items():
            self.assertEqual(tuple(cuts), (*range(2, 26), 125))
            for k, (base, units) in cuts.items():
                for box, last_negative in [(base, 24), (units, 25)]:
                    lo, hi, radius = box
                    self.assertTrue(lo <= hi and radius >= 0)
                    if n == four.N and k <= last_negative:
                        self.assertLess(hi, 0)
                    else:
                        self.assertGreater(lo, 0)

    def test_whole_cells(self):
        with redirect_stdout(StringIO()) as buf:
            data = all_cuts.run()
        self.assertEqual(buf.getvalue(), (NOTES/"all-cuts-run.txt").read_text())
        self.assertEqual(set(data), {(n, u) for n in (four.N, row.N) for u in (False, True)})
        for (n, units), cells in data.items():
            edge = 1
            for tag, left, right, margin in cells:
                self.assertEqual(left, edge)
                self.assertLess(left, right)
                self.assertGreater(margin, 0)
                edge = right
            self.assertEqual(edge, 625 if units else 125)
            # A single strictly increasing block joins certified negative
            # and positive values. The first block starts from exact zero.
            labels = [tag for tag, _ in groupby(cells, key=lambda cell: cell[0])]
            if n == four.N:
                self.assertEqual(labels, ["decreasing", "negative", "increasing", "positive"])
                rising = [cell for cell in cells if cell[0] == "increasing"]
                bracket = (F(525,16), F(275,8)) if units else (F(387,16), F(775,32))
                self.assertEqual((rising[0][1], rising[-1][2]), bracket)
            else:
                self.assertEqual(labels, ["increasing", "positive"])

    def test_constants_and_series(self):
        self.assertGreater(F(27, 10)**32, 2**45)
        self.assertGreater(sum(F(1, factorial(i)) for i in range(5)), F(27, 10))
        self.assertGreater(sum(F(3, 2)**i/factorial(i) for i in range(4)), 4)
        # An artificial finite series with both signs. At rational t,
        # bound exp(-t) independently by its alternating series.
        cs = [0, 1, -3, 2, -7]+[0]*100
        a, b = F(1, 2), F(33, 64)
        intervals = all_cuts.series(cs, a, b)
        for t in (a, (a+b)/2, b):
            lower = sum((-t)**i/factorial(i) for i in range(24))
            upper = lower+t**24/factorial(24)
            for offset, (lo, hi) in enumerate(intervals):
                ends = [[F(c, n**(1-offset))*r**n for r in (lower, upper)]
                        for n, c in enumerate(cs[1:5], 1)]
                self.assertLessEqual(lo, sum(map(min, ends)))
                self.assertGreaterEqual(hi, sum(map(max, ends)))
        with self.assertRaises(AssertionError):
            all_cuts.series(cs[:5], a, b)

    def test_reflection_and_shifts(self):
        # A unit tail below k=5 must reflect the first base term with a
        # minus sign. Test an odd surrogate whose translates are explicit.
        def fake(k):
            t = k-1/k
            return t, t, F(0)
        for k in (2, 3, 5, 25):
            expected = F(164, 5)*(k-F(1,k))
            self.assertEqual(first_cut.unit_tail(fake, k), (expected, expected, 0))
            if k < 5:
                wrong = 4*fake(F(5,k))[0]+12*fake(F(k))[0]+4*fake(F(5*k))[0]
                self.assertNotEqual(expected, wrong)

    def test_regrouping_and_area(self):
        paths = ((-10, -10, 16, 12), (2, 2, 4, 0))
        self.assertEqual([2*sum(map(abs, p)) for p in paths], [96, 16])
        self.assertEqual([(a+c, b+d) for a,b,c,d in paths], [(6,2), (6,2)])
        # Twice a times the normalized Gaussian area is 3-2*a*r^2.
        r = F(3)
        def area_factor(a):
            return 3/(2*a)-r*r
        self.assertEqual([area_factor(a) for a in (F(1,12), F(1,6), F(1,3))],
                         [9, 0, F(-9, 2)])
