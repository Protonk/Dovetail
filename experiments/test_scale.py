"""Plain-copy tests of the three measurements and their joint interpretation."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd, isqrt
from pathlib import Path
from unittest import TestCase

import scale_area as path
import scale_joint as joint
import scale_points as points
import scale_rings as rings
from comparison_check import check, check_scale
from comparison_search import search, search_scale
from gram_height import P, height
from machine import packet
from prepare_walk import plus

DATA = Path(__file__).resolve().parents[1]/"reports/scale"


def replay(name, f):
    out = StringIO()
    with redirect_stdout(out):
        result = f()
    if out.getvalue() != (DATA/name).read_text():
        raise AssertionError("different output in "+name)
    return result


class Points(TestCase):
    def test_first_and_refined(self):
        replay("first-box.txt",points.first)
        replay("points.txt",points.report)
        # The shortest point is absent from the old list. Raw generator
        # lengths would have overstated a global minimum by more than two.
        self.assertGreater(min(height(x,6).lo for x,_ in P),1)
        self.assertLess(2*height(6,6).hi,1)

    def test_square_denominator(self):
        # Check against *all* denominators in a small box.
        expected = set()
        for v in range(1,70):
            for u in range(-69,70):
                if gcd(u,v)!=1:
                    continue
                x = F(u,v)
                t = 4*x**3-3*x**2-316*x+1156
                if t>=0 and all(isqrt(k)**2==k for k in (t.numerator,t.denominator)):
                    expected.add(x)
        self.assertEqual({x for x,_ in points.points(69)},expected)

    def test_missing_third(self):
        a,b,c,d = P
        q = points.BASIS[0]
        target = plus(plus(a,b),plus(d,d))
        neg = (q[0],-q[0]-q[1])
        self.assertEqual(plus(plus(neg,neg),neg), target)
        # All combinations of the four old rows obey an index-three congruence in the new basis.
        self.assertTrue(all((x-y-z+t)%3 == 0 for x,y,z,t in points.OLD))
        self.assertFalse((1-0-0+0)%3 == 0)
        # A repeated direction makes the area zero.
        rep = points.gram((q,plus(q,q)),6)
        D = rep[0][0]*rep[1][1]-rep[0][1]*rep[0][1]
        self.assertLessEqual(D.lo,0)
        self.assertGreaterEqual(D.hi,0)


class PathsAndZeros(TestCase):
    def test_signed_areas(self):
        p,n = replay("area.txt",path.measure)
        for v in (p,n):
            self.assertEqual(v.units(15),(joint.LO,joint.HI))
        self.assertLess((p-n).lo,0)
        self.assertGreater((p-n).hi,0)
        w = path.weights(path.DEGREE)
        self.assertTrue(min(w)<0)
        self.assertGreater(sum(map(abs,w)),7)
        self.assertEqual(sum(w),1)

    def test_splitting_controls(self):
        replay("rings.txt",rings.report)
        old,new = rings.data()[1],rings.new_interval()
        self.assertEqual(rings.last(old),(446,446))
        self.assertEqual(rings.last(new),(450,451))
        self.assertFalse(rings.dominates(new,rings.radius(451)))
        self.assertTrue(rings.dominates(new,rings.radius(451,True)))
        for J in (1,10,1000):
            split = F(1,10**134 * 2**(J+2))
            self.assertTrue(9*split**2/2 < F(old[1],rings.UNIT))
            self.assertLess(split,F(1,10**134*2**J))
            self.assertGreater(split,F(3,10**134*2**(J+4)))


class Joint(TestCase):
    def test_both_signs(self):
        replay("joint.txt",joint.report)
        for sign in (-1,1):
            p = joint.table(sign)
            proof = joint.witness(sign,p)
            self.assertEqual(check_scale(p,proof)["result"],"unbounded")
            with self.assertRaises(ValueError):
                check_scale(joint.table(-sign),proof)
            with self.assertRaises(ValueError):
                joint.tight_rows(joint.table(sign,loan=joint.PRICE),joint.ZERO)
            for price,old,minimum,via_sum,answer in (
                    (joint.PRICE,True,True,False,"bounded"),
                    (joint.PRICE,False,True,False,"excluded"),
                    (10*joint.PRICE,False,True,False,"bounded"),
                    (joint.PRICE,False,False,False,"unbounded"),
                    (joint.PRICE,False,True,True,"unbounded")):
                q = joint.table(sign,old=old,loan=price,minimum=minimum,use_sum=via_sum)
                self.assertEqual(check_scale(q,search_scale(q))["result"],answer)
        # Even the weaker union of the two signs has a survivor.
        dropped = joint.table(1)
        del dropped["rows"][3:5]
        self.assertEqual(check_scale(dropped,search_scale(dropped))["result"],"unbounded")

    def test_erase_strict(self):
        z = [0,2,1]
        rows = list(product((-1,0,1),repeat=3))
        rows = [list(r) for r in rows if joint.dot(r,z)<=0]
        for a,b in product(rows, repeat=2):
            p = packet(["scale","value"],[a,b])
            active = joint.tight_rows(p,z)
            q = packet(["scale","value"],[p["rows"][i] for i in active])
            full = search(p)
            core = search(q)
            self.assertEqual(check(p,full)["result"],check(q,core)["result"])
            if "weights" in full:
                self.assertTrue(all(not k or i in active for i,k in enumerate(full["weights"])))
            else:
                self.assertEqual(check_scale(p,joint.lift(p,z,core["vector"]))["result"],"unbounded")
        # The old upper bound only needs positive scale. The period gap
        # violates the zero reading, so deletion is no longer permitted.
        with self.assertRaises(ValueError):
            joint.tight_rows(packet(["scale"],[[-144,1]]),[0,1])
