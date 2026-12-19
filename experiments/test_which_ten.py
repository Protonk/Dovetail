"""Replay both computations. The reciprocity argument is in paper/which-ten.md."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import subprocess
import sys
import unittest

import which_ten as w

ROOT = Path(__file__).resolve().parents[1]


class WhichTen(unittest.TestCase):
    def test_returning_reader(self):
        data = subprocess.check_output(
            [sys.executable, "-B", "experiments/dovetail_check.py", "notes/euler-more-run.txt"],
            cwd=ROOT, text=True)
        self.assertEqual(data,(ROOT/"reports/which-ten/visitor-run.txt").read_text())

    def test_second_check(self):
        with redirect_stdout(StringIO()) as out:
            w.run()
        self.assertEqual(out.getvalue(),(ROOT/"notes/which-ten-run.txt").read_text())

    def test_omitted_places(self):
        self.assertEqual(w.poly(w.H,-40),16**2)
        self.assertTrue(all(w.poly(w.H,l)*w.poly(w.H,l+1)<0 for l in (-41,20,22)))
        # P1 lies above the first root and below the other two.
        self.assertEqual(w.poly(w.H,873)%2197,169)
        self.assertEqual(w.poly(w.H,1211)%2197,8*169)
        self.assertEqual(w.sign(13,(7,3)),1)
        self.assertEqual(w.symbol(8,13),-1)
        # Omitting the exceptional division would give Jacobi value zero.
        self.assertEqual(w.symbol(5*873**2+113*873-5238,169),0)
        self.assertEqual(w.symbol(2,1),1)
        with self.assertRaises(ValueError):
            w.symbol(3,2)
        for n in range(1,96,2):
            for a in range(-9,14):
                j, expected = n,1
                for p in range(3,n+1,2):
                    while j%p==0:
                        e = pow(a,(p-1)//2,p)
                        expected *= -1 if e==p-1 else e
                        j //= p
                self.assertEqual(w.symbol(a,n),expected)

    def test_changed_character(self):
        r = w.poly(w.B,6)%17
        self.assertEqual(r,8)
        self.assertEqual(w.sign(17,(7,7),r),-1)
        self.assertEqual(w.sign(17,(7,7)),1)
        self.assertFalse(any(w.value(q,(2,6,0,2)) for q in (5,13,17)))
        self.assertIsNotNone(w.value(5,(0,6,0,2)))
        self.assertEqual((2*w.GAMMA[0]*0+w.GAMMA[1])%5,0)
        self.assertNotEqual(w.disc(w.G)%5,0)
        for pts in (w.P, w.P[:3]+((0,17),)):
            for root, expected in ((8,1), (12,2)):
                cols = [tuple((1-w.sign(p,a,root if p==17 else None))//2 for a in pts)
                        for p in w.SITES]
                self.assertEqual(w.index(cols),expected)

    def test_conventions(self):
        # Compare the same seven residues with the real components included.
        self.assertEqual([(2*x)%49 for x in (0,0,0,0,21,7,39)], [0,0,0,0,42,14,29])
        for p,ap,unit,order,expected in ((5,-4,2,-2,1),(7,-5,6,1,21)):
            roots = [a for a in range(1,p*p) if a%p and (a*a-ap*a+p)%(p*p)==0]
            self.assertEqual(len(roots),1)
            e = (1-pow(roots[0],-1,p*p))%(p*p)
            if p == 5:
                self.assertTrue(e%5 == 0 and e%25 != 0)
                e //= 5
                order += 2
            self.assertEqual(2*e*e*unit%p*p**order,expected)
            self.assertNotEqual(e*e*unit%p*p**order,expected)  # omit the local 2

    def test_index_control(self):
        # Equal local groups alone need not distinguish these indices.
        vectors = [(0,1,1,0), (1,0,1,1), (0,0,1,1)]
        self.assertEqual(w.index(vectors+[(0,1,0,0)]),1)
        self.assertEqual(w.index(vectors+[(1,1,1,0)]),2)
        self.assertEqual(w.index([(0,0,0,0)]*4),16)
