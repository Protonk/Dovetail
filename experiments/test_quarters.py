from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
import unittest

from crossings import UNKNOWN
import quarters as q
import shared_heights as heights
import walk_rounding as w


class Records(unittest.TestCase):
    def test_frozen(self):
        for program, name in ((q.report, "quarters-first"), (q.follow_up, "quarters-return"),
                              (w.report, "walk-rounding-first")):
            text = StringIO()
            with redirect_stdout(text):
                program()
            self.assertEqual(text.getvalue(), (heights.ARCHIVE / (name+".txt")).read_text())

    def test_scale_and_midpoint(self):
        first, trial = q.squared_bounds()
        self.assertEqual(first, (F("1.022981"), F("1.037449")))
        self.assertEqual(trial, (first[0], F(1056699089479563, 1024000000000000)))
        self.assertLess((F(125, 4))**2 * first[1], 32**2)
        self.assertGreater((F(127, 4))**2 * first[0], 32**2)
        self.assertLess(trial[1], F(64, 63)**2)
        self.assertEqual([q.last(first, r) for r in (32, 64, 128)], [16, UNKNOWN, 63])
        self.assertEqual([q.last(trial, r) for r in (64, 256)], [32, UNKNOWN])
        tie = F(64, 63)**2
        self.assertEqual(q.last((tie, tie), 64), q.TIE)
        for endpoints in ((first[0], tie), (tie, first[1])):
            self.assertIs(q.last(endpoints, 64), UNKNOWN)

    def test_two_different_losses(self):
        first, trial = q.squared_bounds()
        a, t, b, c = q.PROBES
        self.assertTrue(all(q.fits(x, first) for x in q.PROBES))
        self.assertEqual([x for x in q.PROBES if q.fits(x, trial)], [b, c])
        self.assertEqual([q.nearest(x) for x in (a, t, b)], [31, q.TIE, 32])
        for parts in (2, 4):
            self.assertEqual([q.nearest(x, parts) for x in (a, t, b)], [t]*3)
        self.assertEqual(q.quarter(b), q.quarter(c))
        self.assertNotEqual(q.nearest(b, 4), q.nearest(c, 4))

    def test_direct_and_twice(self):
        first, _ = q.squared_bounds()
        self.assertTrue(1 < first[0] <= first[1] < F(6, 5)**2)
        self.assertEqual(q.last(first, 3), 1)
        self.assertEqual(q.last(first, 6), 3)
        self.assertEqual(round(F(q.last(first, 6), 2)), 2)

    def test_return_to_the_heights(self):
        # Independently compute the minimum on each plane by a determinant ratio.
        for t in product(*heights.height_box(heights.gram_line())):
            (a,b,c), (_,d,e), (_,_,f) = heights.matrix(t, heights.BASIS)
            area = a*d-b*b
            volume = area*f + 2*b*c*e - a*e*e - d*c*c
            s2 = F(volume, 2*heights.UNIT*area)
            self.assertLess(F(256, 253)**2, s2)
            self.assertLess(s2, F(64, 63)**2)
            self.assertTrue(heights.above(t, F(256, 253)**2))
            self.assertFalse(heights.above(t, F(64, 63)**2))
            self.assertEqual(q.last((s2, s2), 256), 126)

    def test_quarters_preserve_ties_and_both_sides(self):
        for d in (1, 3, 4, 8, 100):
            for i in range(-2*d, 2*d+1):
                x = F(i, d)
                r = q.quarter(x)
                self.assertEqual(q.nearest(r), q.nearest(x))
                self.assertEqual(q.quarter(r), r)
                self.assertLess(abs(x-r), F(1, 4))
                if x != r:
                    self.assertEqual(4*r % 2, 1)


class Walk(unittest.TestCase):
    def test_two_roundings(self):
        samples = [w.square(2-w.PREV), w.M, w.square(2)]
        self.assertEqual([v-w.M for v in samples], [-7, 0, 9])
        direct = [w.A, w.A, w.A+8*w.B]
        self.assertEqual([w.rounded(v) for v in samples], direct)
        for p in range(54, 107):
            self.assertEqual([w.rounded(v, p) for v in samples], [w.M]*3)
        self.assertEqual([w.rounded(w.rounded(v, 107)) for v in samples], direct)
        self.assertEqual([w.rounded(v, 54, q.to_odd) for v in samples], [w.M]*3)
        saved = [w.rounded(v, 55, q.to_odd) for v in samples]
        self.assertEqual([w.rounded(v) for v in saved], direct)
        for v, r in zip(samples, saved):
            self.assertEqual(r, w.A + 8*w.B*q.quarter(F(v-w.A, 8*w.B)))

    def test_cuts_in_input_order(self):
        # Each pullback lies strictly between the named input and its predecessor.
        for x, cut in ((-1, w.A-2*w.B), (2, w.M)):
            self.assertEqual(w.square(x-w.PREV)-cut, -7)
            self.assertEqual(w.square(x)-cut, 9)
        for x in (-3, -1-w.PREV, -1, 2-w.PREV, 2, 3):
            self.assertEqual(w.rounded(w.square(x)), w.by_input(x))
        # A finer input grid invalidates the shortcut.
        x = 2-F(1, 2**56)
        self.assertGreater(w.square(x), w.M)
        self.assertNotEqual(w.rounded(w.square(x)), w.by_input(x))

    def test_new_baseline(self):
        xs = (1, F(3, 2))
        self.assertEqual([w.rounded(w.square(x), 55, q.to_odd) for x in xs],
                         [w.A+2*w.B]*2)
        self.assertEqual([w.square(x, 1) for x in xs], [12, 13])
