"""A paper walk, a permission protocol and two pairs of identical diaries."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from lantern import Mesh, P, Q, chain, chord2, dot, read, report
from lantern_game import SIDES, deal, move, sit

HERE = Path(__file__).resolve().parents[1]


class Walk(TestCase):
    def test_first_run(self):
        out = StringIO()
        with redirect_stdout(out):
            report()
        self.assertEqual(out.getvalue(), (HERE/"reports/lantern/first.txt").read_text())

    def test_crease_and_frame(self):
        s, t = (tuple(x+sign*y for x,y in zip(P,Q)) for sign in (1,-1))
        self.assertEqual((s,t), ((0,8),(-6,0)))
        self.assertEqual(tuple((x-y)//2 for x,y in zip(s,t)), Q)
        self.assertTrue(all(x % 2 == 0 for x in s+t))
        self.assertEqual((dot(P,P), dot(P,Q), dot(Q,Q)), (25,7,25))
        def area(p,q,scale):
            return scale*abs(p[0]*q[1]-p[1]*q[0])
        self.assertEqual([area(i,j,k) for i,j in [(P,Q),(s,t)] for k in (1,2)],
                         [24,48,48,96])
        self.assertEqual(area((0,5),(0,5),1), 0)
        # The room's coordinates, reduced, hide the duplicated walk as well.
        self.assertEqual(tuple(x%2 for x in s+t), tuple(x%2 for x in (0,10,0,0)))
        self.assertEqual((24,96),(8*3,2*8*6))
        self.assertFalse(24 <= 7*3)
        self.assertTrue(0 <= 7*0 and 8 > 7)  # cancellation at zero would fail

    def test_equal_lengths_and_projection(self):
        for a,h,t in product(range(-3,4), range(1,5), (F(0),F(1,3),F(1))):
            p,q = (-a,h),(a,h)
            d = chord2(p,q,t)
            self.assertEqual((1+t)**2*dot(p,p)-d,t*(2*a)**2)
            self.assertEqual(d, chord2(q,p,t))  # reversing the signed inset
            end = chord2(p,q,1)
            self.assertEqual(d,(1-t)**2*dot(p,p)+t*end)
            v = 1/(1+F(a,h)**2)
            self.assertEqual(v,F(end,4*dot(p,p)))
            self.assertEqual((v*F(a,h))**2, v*(1-v))
        # Two unequal collinear legs do not waste any length.
        self.assertEqual(chord2((1,0),(2,0),1),9)
        self.assertNotEqual(4-9,1)
        # Projection onto the vertical axis of the original section loses all the bend.
        self.assertEqual(P[1]-Q[1],0)
        self.assertEqual(100-chord2(P,Q,1),36)

    def test_cut(self):
        for n in range(1,33):
            for j in range(n+1):
                t=F(j,n)
                self.assertTrue(read("fold", t, True))
                self.assertEqual(read("roll", t, True), t<=F(4,5))
                self.assertEqual(chord2(P,Q,t)==25*(1+t)**2, t==0)
                self.assertEqual(read("fold",t,False),read("roll",t,False))
                if t>F(4,5):
                    earlier=(F(4,5)+t)/2
                    self.assertLess(earlier,t)
                    self.assertFalse(read("roll",earlier,True))
        for length, pair in [(7,(False,False)),(8,(True,False)),(9,(True,False)),(10,(True,True))]:
            self.assertEqual(tuple(read(side,1,True,length) for side in SIDES),pair)


class Sitting(TestCase):
    def test_observations_and_leaks(self):
        def play(side, requests):
            book=[]
            for q in requests:
                book.append(move(side,book,q))
            return book
        requests=["early ? same walk","rival exchange both copies","hint","flat 1/2","lift 4/5"]
        a,b=(play(s,requests) for s in SIDES)
        self.assertEqual(a,b)
        self.assertNotEqual(move("fold",a,"lift 81/100"),move("roll",b,"lift 81/100"))
        # Counterfactual author announces 'permission' precisely on shortages.
        def permission(side,t):
            return not read(side,t,True)
        self.assertNotEqual(permission("fold",1),permission("roll",1))
        for bad in ("early roll","rival new","hint","lift -1","lift 1/2","flat 2","open","lift 1/0"):
            with self.assertRaises(ValueError):
                move("fold",a,bad)
        for bad in ("rival x","hint","last ?","lift 1"):
            with self.assertRaises(ValueError):
                move("roll",[],bad)

    def test_saved_calls_survive_pause(self):
        with TemporaryDirectory() as d:
            log=Path(d)/"desk"
            deal(log,"roll")
            with self.assertRaises(FileExistsError):
                deal(log,"fold")
            def visit(*lines):
                out=StringIO()
                with patch("builtins.input",side_effect=lines),redirect_stdout(out):
                    sit(log)
                return out.getvalue()
            visit("early fold My guess","rival Same metric","pause")
            before=log.read_text()
            result=visit("hint","lift 4/5","lift 81/100","last roll I was short","lift 1","open")
            self.assertTrue(log.read_text().startswith(before))
            self.assertIn("The host gave you the roll.",result)
            records=[json.loads(s) for s in log.read_text().splitlines()[1:]]
            self.assertEqual([r['visit'] for r in records], list(range(1,9)))
            self.assertEqual([r['call'] for r in records if "call" in r],["fold","roll"])
            self.assertEqual([r['answer'] for r in records if "t" in r],["reaches","short","short"])


class Refinement(TestCase):
    def test_old_pins(self):
        # Phases are fractions of a turn. Compare actual inclusion, not just counts.
        def pins(a):
            return {(F(j,a.m),F(2*i+j%2,2*a.n)) for j in range(a.m+1) for i in range(a.n)}
        old=Mesh(3,2)
        for r,s in product(range(1,6),repeat=2):
            new=Mesh(3*r,2*s)
            self.assertEqual(pins(old)<=pins(new),r%2==s%2)
            if r%2==s%2:
                self.assertEqual(old.refine(r,s),new)
            else:
                with self.assertRaises(ValueError):
                    old.refine(r,s)
        for n,m in [(2,4),(3,1),(3,0)]:
            with self.assertRaises(ValueError):
                Mesh(n,m)

    def test_two_pairs_of_rivals(self):
        def run(steps):
            return list(chain((2,s) for s in steps))
        quick=run([2]*12)
        switch=run([2]+[4]*11)
        fixed=run([4]*12)
        diverge=run([8]*12)
        for a,b in [(quick,switch),(fixed,diverge)]:
            self.assertEqual([k.rolled(9) for k in a],[k.rolled(9) for k in b])
            self.assertLess(a[-1].length2()[1],b[-1].length2()[0])
        self.assertEqual([a[2].rolled(F(33,4)) for a in (quick,switch)],["yes","no"])
        self.assertEqual([a.rolled(9) for a in run([2,8]*4)],["no","yes"]*4+["no"])
        self.assertEqual(Mesh(9,12).rolled(9),"?")
        self.assertEqual(quick[0].rolled(10),"yes")
        self.assertEqual([a.certificate(F(1,100)) for a in quick], [False]*3+[True]*10)
        self.assertFalse(switch[-1].certificate(F(1,100)))
        # Reusing the last acceptable receipt for a new, differently sampled mesh.
        self.assertFalse(quick[3].refine(2,8).certificate(F(1,100)))
