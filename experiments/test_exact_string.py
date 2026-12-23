from fractions import Fraction as F
from unittest import TestCase

from exact_string import nonpositive, pin, reaches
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

    def test_positive_last_sign_can_mislead(self):
        # At x=1/2, U_2=0, whereas U_7 is positive.
        values = [1, 1]
        while len(values) < 8:
            values.append(values[-1]-values[-2])
        self.assertEqual((values[2], values[7]), (0, 1))
        self.assertTrue(reaches(8, 2, 10))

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
