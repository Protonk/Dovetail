"""Controls for the shared auxiliary field and the character that failed."""
from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from pathlib import Path
import unittest

from companions import count
import third as t


class Third(unittest.TestCase):
    def test_six_factors(self):
        with redirect_stdout(StringIO()) as buf:
            intervals = t.run()
        notes = Path(__file__).resolve().parents[1] / "notes"
        self.assertEqual(buf.getvalue(), (notes/"third-run.txt").read_text())
        self.assertEqual(len(intervals), 6)
        self.assertEqual({k for k, (a,b) in intervals.items() if a <= 0 <= b},
                         {(234446, -155), (53771, 5)})
        self.assertTrue(all(b > 0 for a,b in intervals.values()))
        # Too short even for the smallest multiplier on the second curve.
        with redirect_stdout(StringIO()):
            lo, hi = t.central([0,1], 53771, 5)
        self.assertLess(lo, 0)
        self.assertGreater(hi, 0)

    def test_points_on_the_two_twists(self):
        for n, cubic, d, u, v, s, orders in (
                (234446, t.four.C, -155, 184, 3, 16, (7,20)),
                (53771, t.row.CUBIC, 5, 48, 1, 136, (5,11))):
            a,b,c = cubic
            numerator = u**3 + a*u*u*v**2 + b*u*v**4 + c*v**6
            self.assertEqual(numerator, d*s*s)
            self.assertNotEqual(numerator, d*(s+1)**2)
            self.assertEqual(gcd(3*13, n*d), 1)
            model = (d*a, d*d*b, d**3*c)
            self.assertEqual(tuple(count(model, p) for p in (3,13)), orders)
            self.assertEqual(gcd(*orders), 1)
            self.assertNotEqual(orders[0] % 13, 0)
            self.assertNotEqual(orders[1] % 3, 0)
            for q in (3, 7, 11, 13, 19):
                self.assertEqual(q+1-count(model,q), t.chi(d,q)*(q+1-count(cubic,q)))

    def test_conductor_and_regular_roots(self):
        for n, q in ((234446,117223), (53771,17)):
            self.assertEqual(t.places(n, 7), q)
            with self.assertRaises(ValueError):
                t.places(n, 5)  # conductor of the character
            with self.assertRaises(ValueError):
                t.places(n, 19)  # split, but the quadratic character at 19 is +1
            self.assertEqual(t.chi(-31,19), 1)
            self.assertEqual(t.chi(5,19), 1)
        self.assertEqual([t.chi(-31,p) for p in (2,5,7,17,3163,117223)],
                         [1,1,1,-1,1,-1])
        self.assertEqual(t.chi(5, 7), -1)

    def test_frobenius_at_seven(self):
        # omega^2 - omega + 8 = 0, alpha = -11+6 omega generates a cube.
        self.assertEqual((-11)**2-11*6+8*6**2, 7**3)
        self.assertNotEqual(6%7, 0)
        self.assertEqual([r for r in range(25) if (r*r-r+8)%25 == 0], [7,19])
        x,y = [(-11+6*r)%25 for r in (7,19)]
        self.assertEqual(x*pow(y,-1,25)%25, 2)
        self.assertEqual(pow(2,4,25), 16)
        self.assertEqual(pow(2,4,5), 1)  # the first level alone is insufficient
        for n in range(2,6):
            m = 5**n
            r,s = [r for r in range(m) if (r*r-r+8)%m == 0]
            ratio = (-11+6*r)*pow(-11+6*s,-1,m)%m
            self.assertEqual(pow(ratio,4*5**(n-1),m), 1)
            self.assertNotEqual(pow(ratio,4*5**(n-2),m), 1)

    def test_dimension_bound(self):
        # Two dimensions allow kappa != 0. Three dimensions cannot fit.
        possible = set()
        for last in range(1, 7):
            for d in range(2,7):
                for earlier in range(5):
                    if last*d + earlier <= 2*last:
                        possible.add((d, earlier))
        self.assertEqual(possible, {(2,0)})

    def test_geometric_multiplicity(self):
        # A formal matrix control. F = [[q,1],[0,q]] has two equal roots
        # in its characteristic polynomial and only one eigenvector direction.
        q = 5
        def fixed(x, y):
            return (q*x+y, q*y) == (q*x, q*y)
        self.assertTrue(fixed(1, 0))
        self.assertFalse(fixed(0, 1))
        self.assertEqual(sum(fixed(x,y) for x in range(5) for y in range(5)), 5)
