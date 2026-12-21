"""Finite controls for the two changes of generators in reports/fable-07."""
import io
import unittest
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path

import third_road as t
from interchange import TWIST, Reduction, cubic
from which_ten import poly, prime


def reduce389(p, point):
    if point is None or point[0].denominator % p == 0:
        return None
    return tuple(n.numerator*pow(n.denominator, -1, p) % p for n in point)


class ThirdRoad(unittest.TestCase):
    def test_ten_terms_and_two_places(self):
        a = [1, 1, -3, 11]
        while len(a) < 10:
            k, r = divmod(a[-3]*a[-1] + 3*a[-2]**2, a[-4])
            self.assertEqual(r, 0)
            a.append(k)
        self.assertEqual(a, [1, 1, -3, 11, 38, 249, -2357, 8767, 496035, -3769372])
        walk = [None, t.P]
        for _ in range(9):
            walk.append(t.add389(walk[-1], t.P))
        self.assertEqual([x.denominator for x, _ in walk[1:]], [n*n for n in a])
        self.assertEqual([i for i, z in enumerate(walk) if reduce389(3, z) is None],
                         [0, 3, 6, 9])
        self.assertEqual([i for i, z in enumerate(walk) if reduce389(5, z) is None],
                         [0, 9])
        v = t.add389(t.add389(t.Q, t.Q), t.Q)
        self.assertEqual(v, (F(56, 25), F(371, 125)))
        self.assertEqual(reduce389(3, v), (2, 1))  # its own negative
        self.assertIsNone(reduce389(5, v))
        rows = {(i, j): tuple(reduce389(p, z) for p in (3, 5))
                for i, point in enumerate(walk[:9])
                for j, z in enumerate((point, t.add389(point, v) if i else v))}
        self.assertEqual({ij for ij in rows if rows[ij][0] == t.Q},
                         {(1, 1), (4, 1), (7, 1)})
        self.assertEqual({ij for ij in rows if rows[ij][1] == t.Q}, {(6, 0), (6, 1)})
        self.assertNotIn((t.Q, t.Q), rows.values())

    def test_plane_bounds(self):
        self.assertIn(0, t.small_points())
        det = t.determinant(*(t.height389(x) for x in (0, 1, -2)))
        self.assertTrue(0 < det.lo <= det.hi < F(154, 1000))
        self.assertLess(4*det.hi, 3*F(1, 4)**2 * 2**2)
        self.assertTrue(prime(TWIST))
        self.assertTrue(all(poly(t.gh.DEN, x) % TWIST for x in range(TWIST)))
        self.assertEqual(t.gh.K, 24)
        m = t.log_positive(TWIST).lo - 8
        self.assertGreater(m, F(367, 100))
        det = t.determinant(*t.twist_heights())
        self.assertTrue(617 < det.lo <= det.hi < 619)
        self.assertLess(4*det.hi, 3*m*m * 8**2)
        self.assertGreater(4*det.lo, 3*m*m * 7**2)  # still have to check 7

    def test_four_primes_of_possible_index(self):
        r = Reduction(17)
        group = [None] + [(x, y) for x in range(17) for y in range(17)
                          if (cubic(x, TWIST) - y*y) % 17 == 0]
        doubles = {r.mul(2, z) for z in group}
        self.assertEqual((len(group), len(doubles)), (24, 6))
        self.assertTrue(doubles.isdisjoint((r.U, r.V, r.add(r.U, r.V))))
        self.assertIsNone(r.mul(4, r.V))
        for ell, p, q in ((3, 17, 19), (5, 5, 43), (7, 3, 47)):
            a, b = t.lines(ell, p), t.lines(ell, q)
            self.assertEqual((len(a), len(b)), (1, 1))
            self.assertFalse(a & b)

    def test_products_and_gap_windows(self):
        output = io.StringIO()
        with redirect_stdout(output):
            t.report()
        record = Path(__file__).resolve().parents[1]/'reports/fable-07/enclosures.txt'
        self.assertEqual(output.getvalue(), record.read_text())
        # From the archived coefficient intervals, conditional on the full formula.
        self.assertTrue(0 < F(743782, 762355) < 1 < F(775164, 756003) < 2)
        self.assertTrue(13 < F(145000000, 10696424) < 16 < F(197000000, 10680612) < 19)
        self.assertGreater(9*756003, 775164)
        self.assertTrue(145000000 < 16*10680612 < 16*10696424 < 197000000)
