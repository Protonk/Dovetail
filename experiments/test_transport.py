"""Exact controls for transported height gaps."""
import unittest
from fractions import Fraction as F

from gram_height import Interval
from paired import coordinates, label
from prepare_walk import rational, height
from three_visits import D, add, scale
from transport import (ACTIONS, M0, R, U, absolute, author, calibration,
                       candidates, decode, from_heights, signed_gap)
from which_ten import value, times


class TransportTests(unittest.TestCase):
    def test_calibration_and_six_replies(self):
        u, c = calibration(8)
        v = u + c.scale(133)
        self.assertGreater(v.lo, 10)
        self.assertLess(6*v.hi, c.lo)
        self.assertEqual(tuple(next(k for k in range(1, 281)
                                    if times(p, k, value(p, R)) is None)
                               for p in (5, 11, 13, 17, 19, 53)),
                         (1, 2, 20, 2, 28, 8))
        for p in (5, 11, 13, 17, 19, 53):
            self.assertEqual(value(p, scale(2, M0)),
                             value(p, add(scale(2, M0), scale(280, R))))
        points = {k: value(53, add(scale(280, R), scale(k, U))) for k in ACTIONS}
        self.assertEqual(len(set(points.values())), 4)
        self.assertEqual(points[1][0], points[-1][0])
        self.assertNotEqual(points[1], points[-1])

    def test_opaque_integer(self):
        u, c = calibration(8)
        for n in (0, 1, -1000, 1000):
            for k, action in ACTIONS.items():
                self.assertIn(action, candidates(c.scale(n)+u.scale(k), 8))
        _, _, _, box = author(280, 0, 1, unsigned=True)
        self.assertEqual(decode(box, True, (280, 840))[1], [(0, 1)])
        self.assertEqual(decode(Interval(F(18606), F(18610)), True, (280, 420))[1],
                         [(0, 1)])

    def test_sign_loss_and_refinement(self):
        u, _ = calibration(8)
        matches = candidates(absolute(u), 8, unsigned=True)
        self.assertIn((0, 1), matches)
        self.assertIn((1, 1), matches)
        boxes = tuple(Interval(F(x), F(x+3)) for x in (10, 11, 27, 29))
        self.assertEqual(from_heights(boxes).hi-from_heights(boxes).lo, 9)
        reversed_boxes = (boxes[1], boxes[0], boxes[3], boxes[2])
        self.assertEqual(from_heights(boxes, True), from_heights(reversed_boxes, True))

    def test_independent_chords(self):
        for point in (M0, scale(2, M0)):
            plus = height(rational(add(point, D)), 3)
            minus = height(rational(add(point, scale(-1, D))), 3)
            measured = (plus-minus).scale(F(1, 2))
            modeled = signed_gap(point, 5)
            self.assertLessEqual(max(measured.lo, modeled.lo),
                                 min(measured.hi, modeled.hi))

    def test_real_histories(self):
        first = M0
        second = add(scale(2, first), scale(280, R))
        rival_first = add(first, scale(-1, U))
        rival_second = add(scale(2, rival_first), scale(700, R))
        def rule(point):
            a, b, c = coordinates(point)
            return int((label(a, b)-4*c) % 8 == 0)
        self.assertEqual((rule(first), rule(second)), (0, 1))
        self.assertEqual((rule(rival_first), rule(rival_second)), (1, 1))
        self.assertEqual(add(rival_first, U), first)
        for p in (5, 11, 13, 17, 19):
            self.assertEqual(value(p, first), value(p, rival_first))
            self.assertEqual(value(p, second), value(p, rival_second))
        for p in (5, 11, 13, 17, 19, 53):
            self.assertEqual(value(p, second), value(p, rival_second))
            self.assertEqual(value(p, add(second, U)), value(p, add(rival_second, U)))
        self.assertNotEqual(value(53, first), value(53, rival_first))
        self.assertEqual(value(53, first), value(53, add(rival_first, U)))
        u, c = calibration(8)
        first_gap = c.scale(280)+u
        rival_gap = c.scale(700)-u
        self.assertLess(first_gap.hi, rival_gap.lo)

    def test_missing_transport(self):
        proper = add(scale(2, M0), scale(280, R))
        improper = add(proper, U)
        self.assertNotEqual(proper, improper)
        for p in (5, 11, 13, 17, 19):
            self.assertEqual(value(p, proper), value(p, improper))
        u, c = calibration(8)
        v = u+c.scale(133)
        self.assertGreater(v.lo, 0)
        self.assertLess(v.hi, c.lo)

    def test_individually_unsigned(self):
        first = tuple(-x//2 for x in U)
        moved = add(first, U)
        self.assertEqual(moved, scale(-1, first))
        second = add(scale(2, first), scale(280, R))
        self.assertEqual(second, add(scale(-1, U), scale(280, R)))
        left = signed_gap(first, 5)
        right = signed_gap(moved, 5)
        self.assertEqual(left, right.scale(-1))
        self.assertEqual(absolute(left), absolute(right))


if __name__ == "__main__":
    unittest.main()
