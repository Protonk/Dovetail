"""Two of the restricted triples, proof of the upper bound, and its limits.

Coordinates use the primed model, 1 for minus, P1 in the low bit. No analytic
input. The pairing and its radical are the mathematical inputs in §§10–11.
"""
from math import gcd
from pathlib import Path
from unittest import TestCase

from one_pair import span, table
from test_deletions import spaces
from test_sol_13 import W, readings, at17, row
from twist_directions import POINTS, comparison, dot, rows
from which_ten import symbol


D = 1 ^ 4
F = at17() + (row(5),row(11))
C = tuple(dict(rows(p))[b] for p,b in [(17,8),(19,6),(137,83)])


class Visible(TestCase):
    def test_equality_without_a_drop(self):
        # d=1 has four rational points with 16 distinct combinations.
        self.assertEqual(len(readings(span((1,2,4,8)), F)), 16)
        self.assertEqual(comparison(1), (0,W))
        self.assertEqual(table(())[1], W)
        # Same image at 17 on 118081. Its strict decrease uses B2 from §11.
        KT = span((8,9))
        self.assertEqual(readings(KT, at17()), readings(W, at17()))
        self.assertEqual(len(readings(KT,F)), 4)
        self.assertEqual(table((118081,))[1], W)

    def test_order_ratio_needs_torsion_correction(self):
        # Abstract rank 0, no obstruction group, one rational summand C2.
        def torsion(n):
            return gcd(2, 2**n)
        orders = [torsion(n) for n in range(4)]
        ratios = [b//a for a,b in zip(orders, orders[1:])]
        self.assertEqual(ratios, [2,1,1])
        self.assertEqual([r*orders[i]*orders[1]//orders[i+1]
                          for i,r in enumerate(ratios)], [2,2,2])

    def test_slope_sixteen(self):
        # Factor the actual cubic restricted to the line through -P1.
        def s(t):
            return t*t + t + 31
        def f(t):
            return s(t)**2 - 4*(238 + 4*t)
        def derivative(t):
            return 2*s(t)*(2*t+1)-16
        for t in range(-3,18):
            for u in range(-3,6):
                x,y = u-10,3+t*u
                self.assertEqual(x**3-x*x-79*x+289-y*y-x*y,
                                 u*(u*u-s(t)*u+238+4*t))
        self.assertEqual(f(16), (7*43)**2)
        self.assertEqual(derivative(16), 19982)
        self.assertEqual(gcd(derivative(16),301), 1)
        for p,r,sign in ((3,0,1), (83,45,-1)):
            self.assertEqual([t for t in range(p) if f(t)%p == 0], [r])
            self.assertNotEqual(derivative(r)%p, 0)
            self.assertEqual(symbol(16-r,p), sign)
        # Contrast the old pair U,V, whose entry vanishes here.
        coeffs, radical, _ = table((3,83))
        self.assertEqual(coeffs[0], '1')
        self.assertIn(11,radical)

    def test_hide_either_point(self):
        self.assertEqual(comparison(249),(0,W))
        self.assertEqual(C, (7,2,8))
        W2 = table((3,83))[1]
        self.assertEqual(W2, span((11,14)))
        self.assertEqual(len(readings(W2,at17())),2)
        paper = (Path(__file__).resolve().parents[1]/'paper/which-ten.md').read_text()
        for x,y,m,_ in POINTS[249]:
            self.assertEqual(y*y, x**3-3*249*x*x-1264*249**2*x+18496*249**3)
            # For these points no derivative branch is needed.
            for p,b in ((17,0),(17,12),(5,1),(11,10),(17,8),(19,6),(137,83)):
                self.assertNotEqual((x-249*b)%p,0)
                self.assertEqual(symbol(x-249*b,p),(-1)**dot(m,dict(rows(p))[b]))
            bits = ''.join(str(dot(m,b)) for b in F)
            self.assertIn(f'| $({x},{y})$ | {bits} |',paper)
            self.assertEqual(tuple(dot(m,b) for b in C), (0,1,1))
            self.assertEqual(readings(span((m,)), C), readings(W2, C))
            self.assertNotIn(D,span((m,)))
        self.assertEqual(11^14,D)

    def test_every_possible_drop(self):
        candidates = [x for x in spaces() if len(x) in (1,4,16)]
        planes = [x for x in candidates if len(readings(x,C))==2]
        self.assertEqual(len(planes),7)
        for x in planes:
            self.assertIn(D,x)
            self.assertEqual(len(x),4)
            later = [y for y in candidates if set(y) <= set(x)]
            self.assertEqual(set(later), {x,(0,)})
            for witness in set(x)-{0,D}:
                self.assertEqual([y for y in later if witness in y],[x])
                # Without parity the visible line could survive alone.
                self.assertEqual(readings(span((witness,)), C), readings(x, C))
                self.assertNotIn(D,span((witness,)))
