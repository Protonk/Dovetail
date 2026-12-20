from itertools import product
from unittest import TestCase
from origins import adjacent, cube, defects, parity, points


class OriginTests(TestCase):
    def test_cycle(self):
        for p in (59, 101):
            self.assertEqual(len(points(p)), p+1)
        self.assertNotEqual(len(points(13)), 14)
        for x, y in product(range(-3, 4), repeat=2):
            for r in range(1, 4):
                self.assertEqual(adjacent(x, y, r, r), 0)
        self.assertEqual(adjacent(1, 2, 1, 2), 1)

    def test_minimum(self):
        q = cube(3)
        for mask in range(1, 1 << len(q)):
            weights = {v: 1 for i, v in enumerate(q) if mask >> i & 1}
            self.assertEqual(all(not defects(weights, i) for i in range(3)), weights == q)
        for w in product(range(3), repeat=4):
            weights = dict(zip(cube(2), w))
            self.assertEqual(all(not defects(weights, i) for i in range(2)), len(set(w)) == 1)

    def test_outside_unit_cube(self):
        weights = {(x, y): w for x, w in [(-3, 1), (0, 2), (5, 1)] for y in (-1, 2)}
        self.assertEqual(parity(weights), {v: 2 for v in cube(2)})
        for i in range(2):
            self.assertEqual(defects(weights, i), {})
        # Equal parity mass alone does not balance the individual lines.
        shifted = cube(2)
        shifted[2, 0] = shifted.pop((0, 0))
        self.assertEqual(parity(shifted), parity(cube(2)))
        self.assertNotEqual(defects(shifted, 1), {})
