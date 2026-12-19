"""Finite controls for the second Fable visit, separate from the descent theorem."""
from contextlib import redirect_stdout
from io import StringIO
from math import prod
from pathlib import Path
import unittest

import which_descent as d
import which_ten as w
import prescribe as t


class Descent(unittest.TestCase):
    def test_replay(self):
        out = StringIO()
        with redirect_stdout(out):
            d.run()
        saved = Path(__file__).resolve().parents[1]/"reports/fable-02/descent-run.txt"
        self.assertEqual(out.getvalue(), saved.read_text())

    def test_bound_and_missing_witness(self):
        roots, forms = d.linear_box()
        self.assertEqual(sum(map(len,roots.values())),43)
        self.assertEqual(forms[73,18], (5,-17))
        self.assertEqual(d.norm(5,-17), 2*17*73)
        self.assertEqual(roots[73],[18])
        self.assertNotIn((73,18),d.linear_box(16)[1])
        # Prime 137 splits, so the two witnesses also account for the third.
        self.assertEqual(roots[137],[32,43,63])
        self.assertEqual([r for r in roots[137] if (137,r) in forms],[43,63])
        self.assertEqual(roots[139],[58,102,119])

    def test_norm_restrictions(self):
        with self.assertRaises(ValueError):
            d.witness(2,-12)
        self.assertEqual(d.norm(1,-5),50)
        self.assertIsNone(d.witness(1,-5))  # largest prime occurs twice
        self.assertEqual((d.norm(2,15),d.norm(2,17)),(-5**3*11, -13*17))
        self.assertEqual(d.witness(2,17),(17,0))
        self.assertEqual(w.resultant(w.G,w.BETA),-d.norm(2,15)*d.norm(2,17))
        for p,q in [(5,11),(13,17)]:
            self.assertEqual(prod(w.sign(l,w.P[1]) for l in (p,q)), -1)

    def test_orders_and_lifts(self):
        self.assertEqual(abs(w.det(list(d.BASIS))),1)
        for v,orders in zip(d.BASIS,[(12,5,3,10),(12,10,9,5),(1,10,18,5),(1,1,18,20)]):
            for p,z,n in zip(d.ORDER,d.record(v),orders):
                self.assertEqual(next(j for j in range(1,25) if w.times(p,j,z) is None),n)
        p,q = (d.record(v)[0] for v in d.BASIS[:2])
        self.assertNotIn(q,[w.times(17,i,p) for i in range(12)])
        self.assertEqual(d.record((-1,-1,0,1))[0],(2,16))  # double, not O
        self.assertEqual(d.record((0,-1,1,0))[1],(0,3))
        self.assertEqual(d.record(tuple(18*n for n in d.V)),(None,None,None,(3,7)))
        self.assertNotEqual(d.record(tuple(18*n for n in d.V)),d.record((0,-6,2,0)))

    def test_general_twists(self):
        out = StringIO()
        with redirect_stdout(out):
            t.run()
        saved = Path(__file__).resolve().parents[1]/"reports/fable-02/prescribe-run.txt"
        self.assertEqual(out.getvalue(), saved.read_text())
        row = dict.fromkeys(w.SITES)
        self.assertEqual(t.prescribe(row)[1:3],(40,0))
        for pt in (None,(5,10),(7,3)):
            row[13],row[17] = pt,(7,7)
            self.assertEqual(t.prescribe(row)[:4], w.twist(t.BASE,(pt,(7,7)))[:4])
        for bad,pt in ((2,None),(117223,None),(4,None),(13,(1,0))):
            with self.assertRaises(ValueError):
                t.prescribe({**row,bad:pt})

    def test_several_roots(self):
        # Lifting to p^2 alone does not fix the remaining unit.
        self.assertEqual(t.root_lift(13,2,13),873)
        self.assertNotEqual(t.root_lift(13,2,13*5),873)
        self.assertEqual((w.poly(w.H,873)//169 * pow(25,-1,13))%13,12)
        roots = {p: next(pt for pt in w.points(p)
                         if pt and (8*pt[1]+4*pt[0])%p==0) for p in w.SITES}
        self.assertEqual(t.prescribe(roots)[4],prod(w.SITES))
