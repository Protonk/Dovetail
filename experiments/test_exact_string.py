from fractions import Fraction as F
from math import comb, isqrt
from unittest import TestCase

from exact_string import first_crossing, nonpositive, pin, reaches
from twelfth import winners


class StringDecision(TestCase):
    def test_first_record_and_equality(self):
        self.assertFalse(reaches(9, 12, 9))
        self.assertFalse(reaches(3, 2, 10-F(1, 10**50)))
        self.assertTrue(reaches(3, 2, 10))
        self.assertTrue(reaches(3, 2, 10+F(1, 10**50)))
        self.assertTrue(reaches(3, 2, F(5, 2), F(3, 2), 2))

    def test_shortcuts_and_input(self):
        for s in (0, 7, 8):
            self.assertFalse(reaches(8, 2, s))
        self.assertTrue(reaches(8, 2, 20))
        with self.assertRaises(ValueError):
            reaches(9, 3, 10)
        with self.assertRaises(TypeError):
            reaches(3, 2, 10.0)

    def test_pair_sign(self):
        for a in range(-6, 7):
            for b in range(-6, 7):
                for c in (0, F(1, 3), F(5, 4)):
                    self.assertEqual(nonpositive(a, b, c*c), a+b*c <= 0)

    def test_irrational_sign(self):
        # Two consecutive points bracketing sqrt(2), even far below one ulp.
        scale = 10**100
        floor = isqrt(2*scale*scale)
        lo, hi = F(floor, scale), F(floor+1, scale)
        self.assertFalse(nonpositive(-lo, 1, 2))
        self.assertTrue(nonpositive(-hi, 1, 2))
        self.assertTrue(nonpositive(lo, -1, 2))
        self.assertFalse(nonpositive(hi, -1, 2))
        self.assertRaises(ValueError, nonpositive, 1, 1, -1)
        self.assertRaises(TypeError, nonpositive, 1, 1, 2.0)

    def test_all_terms(self):
        # Evaluate the closed binomial expansion at rational x. Check every
        # possible stopping cap, including immediately before the first hit.
        for x in (F(1, 2), F(2, 3), F(9, 10), F(19, 20), F(99, 100)):
            r = 1-x
            first = None
            for n in range(2, 33):
                i = n-1
                u = sum((-1)**k*comb(i-k, k)*(2*x)**(i-2*k) for k in range(i//2+1))
                if first is None and u <= 0:
                    first = n
                self.assertEqual(first_crossing(n, r*r), first)
                if n >= 3:
                    # s²−H² = r², mR = 1.
                    self.assertEqual(reaches(n, 2, (1+r*r)/2, F(1, 2), (1-r*r)/2),
                                     first is not None)
        self.assertEqual(first_crossing(3, F(1, 4)), 3)
        self.assertIsNone(first_crossing(2, F(1, 4)))
        self.assertEqual(first_crossing(8, F(1, 4)), 3)

    def test_dimensions_and_branches(self):
        for args in ((2, 2, 8), (3, 0, 8), (3, 3, 8), (3, 2, -1), (3, 2, 8, 0),
                     (3, 2, 8, 1, 0), (3, 2, 8, 1, -1), (True, 2, 8)):
            self.assertRaises(ValueError, reaches, *args)
        for args in ((3, 2, 8.0), (3, 2, 8, False), (3, 2, 8, 1, 1.0)):
            self.assertRaises(TypeError, reaches, *args)
        self.assertTrue(reaches(3, 2, 5, 2, 3))  # d=1
        self.assertFalse(reaches(3, 2, 3, 2, 3))  # d=0
        for args in ((1, F(1, 4)), (3, 0), (3, 1), (3, -1), (3, 0.25)):
            self.assertRaises(ValueError, first_crossing, *args)

    def test_positive_last_sign_can_mislead(self):
        # At x=1/2, U_2=0, whereas U_7 is positive.
        values = [1, 1]
        while len(values) < 8:
            values.append(values[-1]-values[-2])
        self.assertEqual((values[2], values[7]), (0, 1))
        self.assertTrue(reaches(8, 2, 10))

    def test_earlier_even_strip(self):
        # Direct distances to even neighbours, with smaller strip second
        # in the lexicographic ordering. Exercise many exact ties.
        for m in (5, 7, 9, 127, 128, 129, 384, 1024):
            for j in range(m+1):
                target = 128*j*j
                q = pin(m, j)
                low = 2*(target//(2*m))
                self.assertEqual(q, min((abs(target-m*s), s) for s in (low, low+2))[1])
                self.assertTrue(-m <= m*q-target < m)
        self.assertEqual(pin(384, 3), 2)
        self.assertEqual(pin(127, 1), 2)
        self.assertEqual(pin(129, 1), 0)

    def test_first_bit(self):
        three = winners(3)
        self.assertEqual({key: [pin(3, j) for j in group] for key, group in three.items()},
                         {"quadratic": [42], "Runge": [0], "quartic": [170]})
        four = winners(4)
        self.assertEqual(four["quadratic"], four["quartic"])
        self.assertEqual(pin(4, 2), 128)
        self.assertEqual(pin(128, 1), 0)  # exactly between two stops
        for m in range(5, 100):
            for sheet, group in winners(m).items():
                for j in group:
                    q = pin(m, j)
                    self.assertTrue(-m <= m*q-128*j*j < m)
                    if sheet == "quartic":
                        self.assertTrue(128 <= q <= 232)
                    else:
                        self.assertTrue(0 <= q <= 74)
        self.assertLess(74**2*904, 81*256**2)
        self.assertGreater(128**2*729, 81*256**2)
