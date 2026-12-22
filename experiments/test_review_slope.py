from fractions import Fraction as F
from itertools import product
import unittest

from anchors import gap
from review_slope import (ordinary_witnesses, read_slope, review_slope,
                          signed_change, slope_signal, special_sheets)


class ReviewSlopeTests(unittest.TestCase):
    def test_special_gap_and_collision(self):
        for y in (F(-1), F(1, 2), F(3, 7), F(-2, 3)):
            sheets = special_sheets(y)
            self.assertEqual({review_slope(y, *s) for s in sheets}, {None})
            for a, d, c in sheets:
                signal = slope_signal(a, d, c)
                for t in (F(-3, 2), F(0), F(3, 7), F(2)):
                    self.assertEqual(gap(signal, t, 1), 0)
                    self.assertEqual(gap(signal, t, 2), 0)
                    self.assertEqual(gap(signal, t, 3), c)
                    self.assertEqual(gap(signal, t), a+(d-c/2)*t+c*t*t/2)
                self.assertEqual(signed_change(signal, 0), d)
                for x in (F(-1), F(1, 2), F(3, 7), F(-2, 3), F(2)):
                    if x != y:
                        self.assertEqual(read_slope(None, x, signed_change(signal, x)), c == 0)
                at_missing = signed_change(signal, y)
                self.assertIn(at_missing, (0, 1))
                if c:
                    self.assertEqual(at_missing, 1-d)
                    self.assertTrue(read_slope(None, y, at_missing))

    def test_every_review_has_first_reader_witnesses(self):
        for y, a, d, c in product((F(1, 2), F(-1)), (F(0), F(1)),
                                   (F(0), F(1), F(2, 3)),
                                   (F(0), F(1), F(-1), F(2), F(-2))):
            review = review_slope(y, a, d, c)
            if review is None:
                witnesses = [s for s in special_sheets(y) if s[1] == d]
            else:
                witnesses = ordinary_witnesses(y, d)
            self.assertEqual({w[2] == 0 for w in witnesses}, {True, False})
            for witness in witnesses:
                signal = slope_signal(*witness)
                self.assertEqual(signed_change(signal, 0), d)
                self.assertEqual(review_slope(y, *witness), review)
            for x in (-2, -1, F(1, 2), 1, 2):
                if x != y:
                    signal = slope_signal(a, d, c)
                    self.assertEqual(read_slope(review, x, signed_change(signal, x)), c == 0)

    def test_positive_error_allows_zero_and_nonzero(self):
        x, e, d = F(7, 3), F(1, 100), F(5)
        c = e/x
        straight = slope_signal(0, d, 0)
        curved = slope_signal(0, d, c)
        reported = signed_change(straight, x)
        self.assertEqual(signed_change(curved, 0), d)
        self.assertEqual(abs(signed_change(curved, x)-reported), e)
        self.assertNotEqual(gap(curved, 0, 3), gap(straight, 0, 3))

    def test_reflection(self):
        for c in (F(0), F(12), F(-5, 3)):
            signal = slope_signal(1, c/2, c)
            self.assertEqual(signed_change(signal, 0), c/2)
            self.assertEqual(signed_change(signal, F(-1, 2)), 0)
            self.assertEqual(signed_change(signal, 2), 5*c/2)
        self.assertEqual(signed_change(slope_signal(1, 0, 12), 0), 0)


if __name__ == '__main__':
    unittest.main()
