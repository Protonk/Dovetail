"""Checks for the return sitting. No external class-group or rank tables."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import TestCase

import descent_audit as audit
import fourteen as f
import which_ten as w
import which_descent as d


class Return(TestCase):
    def test_records(self):
        directory = Path(__file__).resolve().parents[1]/"reports/fable-02"
        for run,name in ((audit.run,"audit-run"),(f.first,"law-first")):
            out = StringIO()
            with redirect_stdout(out):
                run()
            self.assertEqual(out.getvalue(),(directory/(name+".txt")).read_text())
        with redirect_stdout(out):
            f.verify()
        self.assertEqual(out.getvalue(),(directory/"ray-proof.txt").read_text())

    def test_missing_prime(self):
        for p,rr in [(17,[0]),(19,[]),(137,[43,63]),(139,[58,102,102]),(7,[1])]:
            with self.assertRaises(AssertionError):
                audit.check_roots(p,rr)
        roots,_ = d.linear_box()
        self.assertEqual(sum(map(len,roots.values())),43)
        self.assertEqual([p for p in d.PRIMES if audit.root_resultant(p)],
                         [3,7,37,41,61,67,71,83,97,103,127,131])
        self.assertNotEqual(4*43%137,(-9)%137)
        self.assertEqual((4*32+9)%137,0)

    def test_class_group(self):
        # Possible quotients for independent generators A,B mod 2.
        # Coordinates in C_n x C_2 with A=(1,0), B=(1,1).
        for n in (2,4):
            images = [(0,0),(0,0),(2%n,0),(0,1)]
            self.assertEqual(len({((a[0]+b[0])%n,(a[1]+b[1])%2)
                                  for a in images for b in images}),n)
        # A rational prime meeting several linear factors is not a single ideal.
        with self.assertRaises(ValueError):
            audit.support((0,17),17**3)

    def test_ray_correction(self):
        # With the original root the four signs cancel, but -1 distinguishes
        # this ideal from a narrow ray square. The inert prime at 3 corrects it.
        n = 5*11*13*17
        self.assertEqual(w.symbol(-1,n),-1)
        self.assertEqual(w.symbol(-1,27*n),1)
        self.assertEqual(w.symbol(-1,11*17*19),1)
        self.assertTrue(all(w.poly(w.G,x)%3 for x in range(3)))
        for pt in w.P:
            self.assertEqual(w.sign(11,pt)*w.sign(17,pt)*w.sign(19,pt,6),1)
        pt = w.P[0]
        self.assertEqual(w.sign(11,pt)*w.sign(17,pt,8)*w.sign(19,pt,6),-1)
        self.assertEqual((8*w.P[2][1]+4*w.P[2][0])%19,0)
        self.assertEqual(w.sign(19,w.P[2],6),1)

    def test_small_move(self):
        # Another move that fixes the four old coordinates gives only two.
        v = tuple(5*a for a in w.MOVES[0])
        self.assertEqual(d.record(v),(None,)*4)
        q = w.value(19,v)
        self.assertEqual(len({w.times(19,i,q) for i in range(14)}),2)
        self.assertNotEqual(w.value(11,tuple(a//2 for a in f.STEP)),None)

    def test_two_columns_at_nineteen(self):
        move = w.MOVES[2]
        a, b, h = w.value(13,move), w.value(19,move), w.value(19,f.STEP)
        self.assertEqual((a,b,h), ((6,8),(8,7),(8,4)))
        self.assertIsNone(w.add(19,b,h))
        self.assertEqual(len({(w.times(13,k,a),w.times(19,k,b))
                              for k in range(140)}),70)
        for v,sign in zip(w.START,(1,-1)):
            x,y = w.value(13,v),w.value(19,v)
            pairs = {(w.add(13,x,w.times(13,i,a)),w.add(19,y,w.times(19,j,h)))
                     for i in range(10) for j in range(14)}
            self.assertEqual(len(pairs),140)
            self.assertEqual(pairs, {(s,t) for s in w.points(13) for t in w.points(19)
                                     if w.sign(13,s)==w.sign(19,t,6)==sign})

    def test_linear_factors(self):
        self.assertEqual([r for r in range(17) if w.poly(w.H,r)%17==0
                          and [w.sign(17,q,r) for q in w.P[:2]]==[1,-1]],[12])
        for p,q,x,y,c in [(5,11,0,9,15),(13,17,11,0,17)]:
            self.assertEqual(next(n for n in range(1,p*q+1)
                                  if (2*x+n)%p==(2*y+n)%q==0),c)
