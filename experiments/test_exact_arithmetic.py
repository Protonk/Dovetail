"""Boundary cases for exact comparisons in the finite replays."""
from fractions import Fraction as F
from unittest import TestCase

from exact_string import pin
from stop import circle
from twelfth import bills, maxima
from zero_editor import intervals
from zero_joint import Board, ROW_B, certificate, prefixes, slacks
from zero_weights import TRIG, box, product


class Arithmetic(TestCase):
    def test_cross_products(self):
        rows = dict(bills(5))
        a, b = rows[0][1]
        u, v = rows[5][1]
        self.assertEqual((a, b), (4, 20000))
        self.assertEqual((u, v), (-141421480200, 1215439054830000000))
        self.assertTrue(all(-2**62 <= z < 2**62 for z in (a, b, u, v)))
        left, right = abs(u)*b, abs(a)*v
        self.assertEqual((left, right), (2828429604000000, 4861756219320000000))
        self.assertLess(left, right)
        # Negative control for ports with signed 63-bit words.
        wrapped = (right+2**62) % 2**63 - 2**62
        self.assertEqual(wrapped, -4361615817534775808)
        self.assertLess(wrapped, left)
        self.assertEqual(maxima(rows.items())["Runge"], [0])
        self.assertEqual((pin(5, 0), pin(5, 5)), (0, 640))

    def test_floor_both_endpoints(self):
        x = F(-1, 3)
        self.assertEqual(box(x, x, 1), (-1, 0))
        self.assertGreater(int(x), x)
        self.assertEqual(product((-1, -1), (1, 1)), (-1, 0))
        for a in ((-TRIG-1, -2), (-1, 3), (1, TRIG)):
            for b in ((-TRIG, -1), (-5, 7), (1, TRIG+1)):
                corners = [F(x*y, TRIG) for x in a for y in b]
                l, r = product(a, b)
                self.assertTrue(l <= min(corners) < l+1 and r-1 < max(corners) <= r)

    def test_negative_start(self):
        # Use a nonnegative Euclidean remainder at every rotation.
        self.assertEqual(divmod(53-16*4, 55), (-1, 44))
        self.assertEqual(list(circle(55, 16, 2))[88][:3], (44, 5, 36))
        self.assertEqual(list(circle(55, -39, 2)), list(circle(55, 16, 2)))

    def test_signed_shortfall(self):
        board = Board()
        bounds, lower = tuple(prefixes(board, intervals()[:37]))[-1]
        slack = slacks(board, ROW_B, bounds)
        balance, indices = certificate(slack, lower)
        self.assertEqual(indices, (-6, 32, -26))
        a, b, c = (slack[j] for j in indices)
        self.assertEqual((a, b, c, lower),
                         (73123755503, 55788433282, 6396526521, 224959978394))
        shortfall = 3*lower-2*(a+b+c)
        self.assertEqual(shortfall, 404262504570)
        self.assertEqual(balance, -shortfall)
        self.assertLess(balance, 0)
        # Equality survives. Reversing the sign would reject feasible input.
        self.assertEqual([certificate((0,)+(1,)*98, m)[0] for m in (1, 2, 3)],
                         [3, 0, -3])
