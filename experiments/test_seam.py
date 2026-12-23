"""Point tests, positive cells, complete records and changes of instrument."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import gcd
from pathlib import Path
from unittest import TestCase

import seam as s
import seam_figures

ROOT = Path(__file__).resolve().parents[1]


def dates(x, z, e, horizon):
    readings = [(x+j*z) % 1 for j in range(horizon)]
    return tuple(next((j for j, y in enumerate(readings, 1)
                       if y > 1-e or (y == 1-e and edge)), None)
                 for edge in (True, False))


class Seams(TestCase):
    def test_replay(self):
        out = StringIO()
        with redirect_stdout(out):
            s.run()
        self.assertEqual(out.getvalue(), (ROOT/'reports/seam/first.txt').read_text())
        for name, draw in seam_figures.FIGURES.items():
            self.assertEqual(draw(), (ROOT/f'paper/seam-{name}.svg').read_text())

    def test_all_cells(self):
        cells = list(s.arrangement(55))
        self.assertEqual(sorted(i for i, *_ in cells), list(range(62)))
        self.assertEqual(tuple(map(sum, zip(*(w for _, w, *_ in cells)))), (0, 1))
        for i, width, point, arc in cells:
            self.assertGreater(s.sign(width), 0)
            self.assertNotIn('=', arc)
            self.assertEqual(len(point), 55)
            self.assertIsNotNone(s.first(arc, True))
            self.assertEqual(s.first(point, False), s.first(arc, True))
            if 7 <= i < 31:
                self.assertEqual((s.first(point, False), s.first(point, True)), (i-6, i+25))
            else:
                self.assertEqual(s.first(point, False), s.first(point, True))
            # A different calculation at both ends of the certified step interval.
            for z in (s.LO, s.HI):
                for x, word in ((-i*z, point), (-i*z+(width[0]*z+width[1])/2, arc)):
                    costs = [10-(7*z-2)-(x+j*z) % 1 for j in range(55)]
                    self.assertEqual(word, ''.join('+' if c < 9 else '=' if c == 9 else '.'
                                                   for c in costs))
        # Same first date, different later entries.
        pt, arc = s.record(31, 55)
        self.assertNotEqual(pt, arc)
        self.assertEqual(s.first(pt, True), s.first(arc, True))

    def test_every_horizon(self):
        cells = list(s.arrangement(55))
        for n in range(1, 56):
            dry, left = s.totals(cells, n, False)
            other, right = s.totals(cells, n, True)
            self.assertEqual(dry, other)
            self.assertEqual(set(right)-set(left), {i for i in range(7, 31) if i-7 < n <= i+24})
            self.assertEqual(s.sign(dry) > 0, n < 31)
            self.assertEqual(bool(left), n < 31)
            self.assertEqual(bool(right), n < 55)
            if n >= 31:
                self.assertEqual(len(right), 55-n)
        self.assertEqual(s.totals(cells, 30, False)[0], s.D)
        self.assertEqual(s.gap_file(31), {s.E: 24, s.D: 7})
        self.assertEqual(s.gap_file(55), {s.sub(s.E, s.D): 24, s.D: 31})

    def test_rational_neighbours(self):
        for a in range(1, 8):
            for b in range(1, 9):
                if gcd(a, b) != 1:
                    continue
                p = next(j for j in range(a) if (1+b*j) % a == 0)
                r, n = (1+b*p)//a, a+b
                for m in (2, 3):
                    z = F(p+m*r, a+m*b)
                    e, d = a*z-p, r-b*z
                    self.assertTrue(0 < d < e < 1)
                    self.assertEqual(dates(-(n-1)*z-d/2, z, e, n+b)[0], n)
                    exceptional = {(-i*z) % 1: (i-a+1, i+b+1) for i in range(a, n)}
                    self.assertEqual(len(exceptional), b)
                    for x, (u, v) in exceptional.items():
                        self.assertEqual(dates(x-d/2, z, e, n+b), (u+a, u+a))
                        self.assertEqual(dates(x+d/2, z, e, n+b), (u, u))
                    # Each endpoint and the midpoint of each mesh interval.
                    for j in range(2*z.denominator):
                        x = F(j, 2*z.denominator)
                        u, v = dates(x, z, e, n+b)
                        self.assertTrue(u <= n and v <= n+b)
                        self.assertEqual((u, v), exceptional.get(x, (u, u)))

    def test_equal_gaps_repeat(self):
        z = F(9, 31)
        e, d = 7*z-2, 7-24*z
        self.assertEqual(e, d)
        self.assertEqual(31*z, 9)
        self.assertEqual({j*z % 1 for j in range(31)}, {j*e for j in range(31)})
        for i in range(31):
            u, v = dates(i*e, z, e, 31)
            self.assertIsNotNone(u)
            self.assertIsNone(v)
            self.assertEqual(dates((i+F(1, 2))*e, z, e, 31), (u, u))

    def test_first_convergent_budget(self):
        # Narrower comparison than the one needed by the diary.
        self.assertLess(2**569, 3**359)
        self.assertLess(3**306, 2**485)
        lo, hi = F(61, 210), F(52, 179)
        self.assertEqual((lo, hi), (2-F(359, 210), 2-F(306, 179)))
        # [0;3,2,3,1,5] and the mediant with the preceding convergent.
        p, q, a, b = 0, 1, 1, 0
        previous = []
        for m in (3, 2, 3, 1, 5):
            a, b, p, q = p, q, m*p+a, m*q+b
            previous.append(q)
        self.assertEqual(previous, [3, 7, 24, 31, 179])
        self.assertEqual((F(p+a, q+b), F(p, q)), (lo, hi))
        self.assertLess(31*(7*hi-2), 2)
        self.assertGreater(179*(7*lo-2), 2)

    def test_forward_and_rounding(self):
        self.assertLess(3**94, 2**149)
        root = s.record(-25, 55)[0]
        self.assertEqual((s.first(root, False), s.first(root, True)), (31, 31))
        self.assertEqual(dates(25*F(16, 55), F(16, 55), F(2, 55), 55), (24, 55))
        for k in range(1, 56):
            self.assertNotIn('=', s.record(-k, 55)[0])
        # Move the dial back a hair and the zero on visit 31 wraps into the strip.
        z = (s.HI+s.LO)/2
        for delta, day in ((-F(1, 10000), 31), (F(1, 10000), 24)):
            self.assertEqual(dates(-30*z+delta, z, 7*z-2, 55), (day, day))
        with self.assertRaises(ValueError):
            s.sign((s.LO.denominator, -s.LO.numerator))

    def test_lift_and_grid(self):
        self.assertGreater(96*F(27, 256), 10)
        self.assertLess(F(30, 256)**2+F(96, 512)**2, 1)
        # Opposite coloured squares in a 2 by 2 board. At y=1/2 the closed
        # horizontal sections cover a full period and the open ones are empty.
        squares = [(F(k, 2), F(k+1, 2)) for k in (0, 1)]
        y = F(1, 2)
        self.assertEqual(sum((b-a)**2 for a, b in squares), F(1, 2))
        self.assertEqual(sum(b-a for a, b in squares if a <= y <= b), 1)
        self.assertEqual(sum(b-a for a, b in squares if a < y < b), 0)
