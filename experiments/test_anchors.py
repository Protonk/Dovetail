"""Exact impulse, anchor and syndrome checks."""
from fractions import Fraction as F
from itertools import combinations
import unittest

from anchors import anchor_rival, even_rival, gap, signal_for, single_error, syndrome


class AnchorTests(unittest.TestCase):
    def test_signal_realization(self):
        for a, b, c in ((1, 0, 6), (1, 6, 0), (7, 0, 0),
                        (F(-2, 3), F(7, 9), F(-11, 5)), (0, 0, 0)):
            signal = signal_for(a, b, c)
            self.assertEqual(sum(w for u, w in signal), 0)
            self.assertEqual(sum(u*w for u, w in signal), 0)
            for t in map(F, (-7, -1, 0, 1, 7)):
                self.assertEqual(gap(signal, t, 1), 0)
                self.assertEqual(gap(signal, t, 2), 0)
                self.assertEqual(gap(signal, t, 3), 2*c)
                self.assertEqual(gap(signal, t), a+b*t+c*t*t)

    def test_anchor_factor(self):
        actual = signal_for(1, 0, 6)
        r, s = F(0), F(1)
        rival = signal_for(*anchor_rival(1, 0, 6, r, s, 0))
        sites = [F(-1), F(0), F(1, 2), F(1), F(2)]
        for t in sites:
            self.assertEqual(gap(rival, t)-gap(actual, t), -6*(t-r)*(t-s))
        for x, y in combinations(sites, 2):
            true = gap(actual, y)-gap(actual, x)
            false = gap(rival, y)-gap(rival, x)
            self.assertEqual(false-true, -6*(y-x)*(x+y-r-s))
        # Signed difference unchanged despite both endpoint reports being wrong.
        self.assertNotEqual(gap(actual, -1), gap(rival, -1))
        self.assertNotEqual(gap(actual, 2), gap(rival, 2))
        self.assertEqual(gap(actual, 2)-gap(actual, -1),
                         gap(rival, 2)-gap(rival, -1))
        with self.assertRaises(ValueError):
            anchor_rival(1, 0, 6, r, r, 0)

    def test_even_anchor(self):
        actual = signal_for(1, 0, 6)
        r = F(2)
        rival = signal_for(*even_rival(1, 6, r, 0))
        sites = range(-4, 5)
        for t in sites:
            self.assertEqual(gap(rival, t)==gap(actual, t), t*t==r*r)
        for x, y in combinations(sites, 2):
            self.assertEqual(gap(rival, y)-gap(rival, x) ==
                             gap(actual, y)-gap(actual, x), x*x==y*y)

    def test_common_offset(self):
        actual = signal_for(1, 6, 6)
        for common in (F(1), F(10**50), F(1, 7)):
            for orientation in (-1, 1):
                rival = signal_for(1+common, orientation*6, 7)
                for t in (-2, 2):
                    self.assertEqual(gap(rival, t)-gap(actual, orientation*t), common+4)
                for h in (F(1), F(3, 2), F(4)):
                    self.assertEqual(gap(rival, h)-gap(actual, orientation*h), common+h*h)
                    self.assertEqual(abs(gap(rival, h)-gap(rival, -h)),
                                     abs(gap(actual, h)-gap(actual, -h)))
        shifted = signal_for(2, 6, 7)
        self.assertEqual((gap(shifted, 2)-gap(shifted, 0))-
                         (gap(actual, 2)-gap(actual, 0)), 4)
        separate = signal_for(1, 7, 6)
        self.assertNotEqual(abs(gap(separate, 2)-gap(separate, -2)),
                            abs(gap(actual, 2)-gap(actual, -2)))

    def test_syndrome(self):
        actual = signal_for(1, 0, 6)
        truth = [gap(actual, t) for t in range(5)]
        self.assertEqual(syndrome(truth), (0, 0))
        for i in range(5):
            for e in (F(-5, 3), F(1), F(9)):
                report = truth.copy()
                report[i] += e
                self.assertEqual(single_error(report), (i, e))
        report = truth.copy()
        report[0] += 1
        report[4] += 2
        self.assertNotEqual(syndrome(report), (0, 0))
        self.assertIsNone(single_error(report))
        alternate = signal_for(1, F(-1, 2), F(13, 2))
        self.assertEqual([gap(alternate, t) for t in range(5)], [1, 7, 26, 58, 103])
        # The one-error candidate says position 2 was wrong, but this
        # equally realizable history has the report there correct.
        self.assertEqual(single_error([1, 7, 26, 55, 97]), (2, 1))
        # A coherent counterfeit passes the consistency check but changes C2.
        rival = signal_for(1, 0, 0)
        self.assertEqual(syndrome(gap(rival, t) for t in range(5)), (0, 0))
        self.assertNotEqual(gap(actual, 0, 3), gap(rival, 0, 3))


if __name__ == "__main__":
    unittest.main()
