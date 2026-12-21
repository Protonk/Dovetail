"""Independent small checks for How Deep? and the two oral examinations."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations, product
from pathlib import Path
import unittest

from depth import Candidate, candidates
from depth_figures import disk, picture
import two_squares as sq
from third_road import twist_heights

ROOT = Path(__file__).resolve().parents[1]
A, B = sq.STRAIGHT, sq.TURNED


class Squares(unittest.TestCase):
    def test_comparisons(self):
        for word in product("ABab", repeat=5):
            self.assertEqual(sq.readings(A, word), sq.readings(B, word))
        self.assertNotEqual(sq.trace(A, "A")[1], sq.trace(B, "A")[1])
        self.assertEqual(sq.readings(A, "Aa"), [25, 0, 25])
        self.assertEqual(sq.first(A, (1, 0)), (5, (1, 0)))
        self.assertEqual(sq.first(B, (1, 0)), (25, (3, -4)))
        self.assertEqual(sq.first(B, (3, 4)), (1, (1, 0)))
        self.assertEqual(sq.first(B, (3, -4))[0], 25)
        with self.assertRaises(ValueError):
            sq.first(((1, 1), (2, 2)), (0, 1))
        for pair in (A, B, B[::-1], ((1, -1), (0, 3))):
            for v in product(range(-3, 4), repeat=2):
                n, word = sq.first(pair, v)
                self.assertEqual(sq.move(pair, word), tuple(n*a for a in v))
                for j in range(1, n):
                    x, y = (j*a for a in v)
                    u, w = pair
                    self.assertTrue((x*w[1]-y*w[0]) % sq.det(u, w)
                                    or (u[0]*y-u[1]*x) % sq.det(u, w))

    def test_rowan(self):
        self.assertEqual(sq.strip(-3, 2), (None, 6))
        self.assertEqual(sq.strip(-3, 3), ("bAbAbAb", None))
        for lo, hi in product(range(-8, 1), range(9)):
            word, j = sq.strip(lo, hi)
            if hi-lo < 6:
                self.assertIsNone(word)
                self.assertTrue(0 < j < 7)
                self.assertNotIn(4*j % 7, {y % 7 for y in range(lo, hi+1)})
            else:
                path = sq.trace(B, word)
                self.assertEqual(path[-1], (25, 0))
                self.assertTrue(all(lo <= y <= hi for x, y in path.states))
        with self.assertRaises(ValueError):
            sq.strip(1, 8)

    def test_two_scales(self):
        for pair in (A, B):
            self.assertEqual(sq.reductions(5, 1, pair), (None, None))
        self.assertEqual(sq.reductions(43, 8, A), (None, None))
        self.assertEqual(sq.reductions(43, 8, B), ((42, 41), (25, 4)))
        self.assertNotEqual(sq.reductions(43, 1, B), sq.reductions(43, 8, B))
        x, y, z = twist_heights()
        self.assertLess((z.scale(12)-x.scale(3)+y.scale(4)).hi, x.scale(25).lo)
        self.assertLess((z-x-y).hi, 0)
        self.assertEqual(sq.det(*A), sq.det(*B))

    def test_replay(self):
        record = StringIO()
        with redirect_stdout(record):
            sq.trial()
        self.assertEqual(record.getvalue(), (ROOT/"paper/depth-first.txt").read_text())
        for name in ("two-squares", "seven-lines", "five-steps"):
            self.assertEqual(picture(name), (ROOT/"paper"/(name+".svg")).read_text())

    def test_counting(self):
        self.assertEqual([len(disk(pair, 5)) for pair in (None, A, B)], [81, 5, 5])
        self.assertNotEqual(disk(A, 5), disk(B, 5))
        for radius in range(26):
            self.assertEqual(len(disk(A, radius)), len(disk(B, radius)))
        self.assertEqual(sq.square((25-5, 0)), 400)
        self.assertEqual(sq.square((25-3, -4)), 500)


class Receipts(unittest.TestCase):
    def test_every_envelope(self):
        for size in range(5):
            for group in combinations((2, 3, 5, 7), size):
                kept = list(candidates(13, 19, 8, group))
                # A separate loop over k and odd s. The numerator is at most 30.
                brute = {Candidate(i, s, k) for i in range(1, 8)
                         if all(i % p for p in group)
                         for k in range(1, 5) for s in range(1, 16, 2)
                         if 13*i*i <= (2**k*s)**2 <= 19*i*i}
                self.assertCountEqual(kept, brute)
                self.assertEqual({c.first_loss() for c in kept} == {8},
                                 2 in group and 7 in group)
                self.assertEqual({(c.odd << c.k)**2 for c in kept} == {16}, size == 4)

    def test_tess(self):
        rows = list(candidates(13, 19, 11, (2, 7)))
        self.assertIn(Candidate(9, 17, 1), rows)
        self.assertIn(Candidate(9, 9, 2), rows)
        self.assertEqual({c.first_loss() for c in candidates(13, 19, 11, (2, 3, 7))}, {8})
        self.assertEqual({c.first_loss() for c in rows}, {4, 8})

    def test_endpoints(self):
        self.assertEqual(list(candidates(16, 16, 2)), [Candidate(1, 1, 2)])
        self.assertFalse(list(candidates(17, 19, 2)))
        with self.assertRaises(TypeError):
            list(candidates(13.0, 19, 8))
        # The counterexamples using I=2 and 7 still fit the tighter arithmetic data.
        lo, hi = F(145759190, 10696424), F(196293512, 10680612)
        self.assertTrue(13 < lo < hi < 19)
        rows = list(candidates(lo, hi, 8))
        self.assertIn(Candidate(7, 13, 1), rows)
        self.assertIn(Candidate(2, 1, 3), rows)
        self.assertIn(Candidate(7, 15, 1), rows)
        self.assertNotIn(Candidate(6, 13, 1), rows)
        rows = list(candidates(F(145000000, 10696424), F(197000000, 10680612), 8))
        self.assertEqual(len(rows), 9)
        self.assertEqual({r.first_loss() for r in candidates(15, 17, 8, (2,))}, {8})
        self.assertEqual({r.first_loss() for r in candidates(16, 16, 8)}, {8, 16, 32})
        # The closing question. With 2, 3 and 5 the exact endpoint changes the answer.
        radius = F(108, 49)
        inside = candidates(16-radius+F(1, 1000), 16+radius, 8, (2, 3, 5))
        self.assertEqual({r.first_loss() for r in inside}, {8})
        boundary = candidates(16-radius, 16+radius, 8, (2, 3, 5))
        self.assertEqual({r.first_loss() for r in boundary}, {4, 8})
