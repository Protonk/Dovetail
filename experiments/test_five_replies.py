"""Five reductions of Stein's curve. External input for the upper bound: rank four (§3).

The lookup for each site is rebuilt by addition on the original integral model.
No generators of the full Mordell–Weil group are assumed.
"""
from fractions import Fraction
from itertools import product
from math import lcm, prod
from unittest import TestCase

import half_ideal as h
import which_ten as w

Q = (4, 3)
NEW = w.P[:3] + (Q,)
# Prime, order, generator index in the paper (one-based), coefficients on NEW.
TABLE = (
    (23, 30, 3, (3, 28, 1, 12)),
    (61, 69, 1, (1, 28, 25, 46)),
    (67, 75, 3, (55, 36, 1, 2)),
    (113, 120, 1, (1, 81, 99, 5)),
    (191, 204, 3, (64, 186, 1, 138)),
)
PRIMES = tuple(p for p, *_ in TABLE)
TARGET = (None, None, None, None, (75, 67))


def record(coeffs, basis=NEW):
    result = []
    for p in PRIMES:
        z = None
        for c, (x, y) in zip(coeffs, basis):
            z = w.add(p, z, w.times(p, c, (x % p, y % p)))
        result.append(z)
    return tuple(result)


def scaled(coeffs, basis=NEW):
    # Kill all parts of the product except the elementary 3-part.
    m = lcm(*(n // 3 for _, n, *_ in TABLE))
    return record([c*m for c in coeffs], basis)


class FiveReplies(TestCase):
    def test_tripling(self):
        # Check P1 + P2 - P4 = 3Q rationally, independently of the finite tables.
        self.assertEqual(len(w.points(5)), 10)  # no rational 3-torsion
        a, b, d = h.coordinates((1, 1, 0, -1))
        x, y = Q
        q = (Fraction(4*x), Fraction(8*y+4*x))
        self.assertEqual(w.poly(w.H, q[0]), q[1]**2)
        self.assertEqual(h.add(q, h.add(q, q)), (Fraction(a, d**2), Fraction(b, d**3)))
        self.assertNotEqual((a, b, d), h.coordinates((1, 1, 0, 1)))

    def test_index_three(self):
        rows = []
        for p, n, i, coefficients in TABLE:
            self.assertTrue(w.prime(p) and w.disc(w.H) % p)
            self.assertEqual(n % 3, 0)
            self.assertNotEqual(n % 9, 0)
            pts = w.points(p)
            x, y = w.P[i-1]
            g = (x % p, y % p)
            self.assertIn(g, pts)
            # List the entire cyclic group, including the return to O.
            order = [None]
            for _ in range(n):
                order.append(w.add(p, order[-1], g))
            self.assertIsNone(order.pop())
            self.assertEqual(set(order), pts)
            self.assertEqual(len(pts), n)
            row = [order.index((x % p, y % p)) for x, y in NEW]
            self.assertEqual(tuple(row), coefficients)
            rows.append(row)
        self.assertEqual([w.det(rows[:i] + rows[i+1:]) % 3 for i in range(5)], [1,1,1,2,2])
        for j in range(4):
            a = (rows[0][j] - rows[1][j] + rows[3][j]) % 3
            b = (rows[2][j] - rows[4][j]) % 3
            self.assertEqual((a,b), (0,0) if j < 3 else (1,2))
        factors = {q for _, n, *_ in TABLE for q in range(2, n+1) if n % q == 0 and w.prime(q)}
        self.assertEqual(factors, {2, 3, 5, 17, 23})
        for q in factors - {3}:
            part = [r for r, (_, n, *_) in zip(rows, TABLE) if n % q == 0]
            if q in (2, 5):
                self.assertEqual(w.det([row[:3] for row in part]) % q, 1)
            else:
                self.assertEqual(len(part), 1)
                self.assertIn(1, part[0][:3])
        self.assertEqual(prod(n for _, n, *_ in TABLE), 3_800_520_000)

    def test_omit_one(self):
        self.assertEqual(lcm(*(n//3 for _, n, *_ in TABLE)), 78200)
        self.assertEqual(w.times(191, 68, (183, 23)), TARGET[-1])
        self.assertIsNone(w.times(191, 3, TARGET[-1]))
        for i, coeffs in enumerate(((1,1,0,1), (1,0,0,1), (0,-1,1,0),
                                    (-1,1,-1,1), (0,0,0,0))):
            self.assertEqual([j for j, (x,y) in enumerate(zip(scaled(coeffs), TARGET)) if x!=y], [i])
        powers = list(product((-1, 0, 1), repeat=4))
        before = {scaled(v, w.P) for v in powers}
        after = {scaled(v) for v in powers}
        self.assertEqual((len(before), len(after)), (27, 81))
        self.assertTrue(before < after)
        self.assertNotIn(scaled((0,0,0,1)), before)
        self.assertNotIn(TARGET, after)
        for i in range(5):
            self.assertEqual(len({r[:i]+r[i+1:] for r in after}), 81)
