from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import ceil
from pathlib import Path
import unittest

from crossings import UNKNOWN
import gram_height as gh
import third_direction as td
import three_labels as labels
from third_sheet import DEST, picture
import which_ten as w


def chord(p,q):
    """A second route to the first two displaced triples, over Q."""
    x,y = p
    u,v = q
    slope = F(v-y,u-x) if x != u else F(3*x*x-2*x-79-y,2*y+x)
    z = slope*(slope+1)+1-x-u
    return z,slope*(x-z)-y-z


class ThirdDirection(unittest.TestCase):
    def test_frozen(self):
        output = StringIO()
        with redirect_stdout(output):
            td.report()
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(output.getvalue(),(root/'reports/third-direction/first.txt').read_text())
        self.assertEqual(picture(),DEST.read_text())

    def test_preimages(self):
        self.assertEqual(len(w.points(3)),7)
        self.assertNotIn(td.reduce_at(17,td.P4),td.image(17,1))
        # The three sign readings on these columns actually have rank three.
        self.assertEqual({tuple(int(w.sign(p,w.value(p,(i,j,0,k)),r) < 0)
                                for p,r in ((17,0),(17,12),(5,1)))
                          for i in range(2) for j in range(2) for k in range(2)},
                         {(i,j,k) for i in range(2) for j in range(2) for k in range(2)})
        global_q, finite, _ = td.sheets()
        self.assertEqual(global_q.count(),36)
        self.assertEqual((global_q - finite).count(),0)
        self.assertEqual((finite - global_q).count(),36)
        t,k = (finite-global_q).pair(1,1)
        self.assertEqual((t.offset,k),((0,0,0,2),2))
        self.assertTrue(all(not td.same_point(t,p) for p in td.PRIMES))
        self.assertFalse(td.local(t,k,31))
        self.assertEqual(td.reduce_at(31,t.third),None)
        self.assertEqual(td.sheets(td.PRIMES+(31,))[1].count(),64)
        for p in td.PRIMES+(31,):
            for k in range(5):
                self.assertEqual(td.image(p,k), {w.times(p,2**k,x) for x in w.points(p)})
        with self.assertRaises(ValueError):
            td.image(2,1)

    def test_odd_parts(self):
        for p,n in zip(td.PRIMES+(31,),[5,18,10,6,7,218,36]):
            p4 = td.reduce_at(p,td.P4)
            self.assertEqual(next(i for i in range(1,n+1) if w.times(p,i,p4) is None),n)
            self.assertEqual(2**td.first_invisible(p),n & -n)
        self.assertEqual([p for p in range(3,32,2)
                          if w.prime(p) and not td.local(td.paths()[0][1],2,p)], [31])

    def test_height(self):
        self.assertEqual(gh.R,468892)
        self.assertEqual(gh.K,24)
        self.assertEqual(gh.twice(1,0),(1,0))
        with self.assertRaises(ValueError):
            gh.certificate(gh.NUM,gh.NUM)
        for p in w.P:
            a,b = gh.twice(p[0],1)
            self.assertEqual(F(a,b),chord(p,p)[0])
        p,r,_,z = w.P
        q = chord(p,r)
        self.assertEqual(q,(176,-2415))
        base = gh.enclose(6,(p,r,q)).volume2()
        self.assertLess(base.lo,0)
        self.assertGreater(base.hi,0)
        self.assertEqual(td.volume2(td.BASE,gh.enclose(6)).units(6),(0,0))
        for n in range(2):
            actual = gh.enclose(6,(p,r,chord(q,z))).volume2()
            predicted = td.volume2(td.paths()[0][n],gh.enclose(6))
            self.assertGreater(actual.lo,0)
            self.assertLess(max(actual.lo,predicted.lo),min(actual.hi,predicted.hi))
            z = chord(z,z)
        self.assertTrue(1 < gh.enclose(6).normal2().lo < gh.enclose(6).normal2().hi < F(16,9))

    def test_resolution(self):
        volume = td.volume_sheet()
        self.assertEqual(volume.rows[0],(True,)*7)
        self.assertEqual(volume.rows[1:],((UNKNOWN,)*3+(False,)*4,)*9)
        self.assertIs(td.rounds_away(td.BASE,2,gh.enclose(6)),UNKNOWN)
        self.assertEqual(td.sheets(stage=3)[2].count(UNKNOWN),8)
        q,local,r = td.sheets()
        q3,local3,r3 = td.sheets(odd=3)
        self.assertEqual(q.rows,r.rows)
        self.assertEqual((q.rows,local.rows),(q3.rows,local3.rows))
        self.assertEqual(r3.count(),45)
        for n in range(9):
            self.assertFalse(q3[n,n])
            self.assertTrue(r3[n,n])
        with self.assertRaises(ValueError):
            td.paths(odd=2)
        with self.assertRaises(ValueError):
            td.rational(td.Triple(td.P1),2)

    def test_same_stage_two_offsets(self):
        # Keep each height enclosure fixed while changing the integer offset.
        lines = []
        for m in range(7):
            for odd in (1, 3):
                grid = td.sheets(stage=m, odd=odd)[2]
                for n, row in enumerate(grid.rows):
                    last_zero = n + 1 if odd == 3 else n
                    for k, answer in enumerate(row, 1):
                        if m < 3 or (m < 5 and odd == 1 and k == n):
                            self.assertIs(answer, UNKNOWN)
                        else:
                            self.assertIs(answer, k <= last_zero)
                lines.append(f"{m} {odd} {grid.count()} {grid.count(False)} {grid.count(UNKNOWN)}")
        archive = Path(__file__).resolve().parents[1] / "reports/opus-02/stage-first.txt"
        self.assertEqual(lines, archive.read_text().splitlines())

    def test_joint_estimate(self):
        root = Path(__file__).resolve().parents[1]/'reports/third-direction'
        for name,fn in [('labels',labels.report),('candidates',labels.keep_both)]:
            out = StringIO()
            with redirect_stdout(out):
                fn()
            self.assertEqual(out.getvalue(),(root/(name+'.txt')).read_text())
        self.assertIs(labels.nearest(labels.scalar(F(1,2))),UNKNOWN)
        self.assertEqual(list(labels.candidates(((labels.scalar(F(-1,2)),),),1)),
                         [((-1,),),((0,),)])
        g = gh.enclose(6)
        rows = labels.frame(g,2)
        self.assertEqual(labels.rounded(rows,8),((7,0,0),(0,7,0),(-2,-1,4)))
        e8 = labels.entries(g,2,labels.rounded(rows,8),8)
        self.assertEqual([[max(map(abs,e.units(6))) for e in row] for row in e8],
                         [[87007,49632,32471],[49632,30315,6232],[32471,6232,34515]])
        for j,count in enumerate((1,1,2,1,2,2,2)):
            scale = 2**j
            all_rows = tuple(labels.candidates(rows,scale))
            self.assertEqual(len(all_rows),count)
            self.assertEqual(labels.error(g,2,labels.rounded(rows,scale),scale) is UNKNOWN,
                             count > 1)
            for a in all_rows:
                bound = labels.error(g,2,a,scale)
                self.assertEqual(bound < 1,j > 0)
                if j == 6:
                    self.assertLessEqual(ceil(bound*10**6),47361)
                # Evaluate sample combinations independently in the old basis.
                for v in product((-1,0,1),repeat=3):
                    x,y,z = (sum(c*d for c,d in zip(v,col)) for col in zip(*a))
                    x,y,z = x+z,y+z,2*z
                    h = sum((i.scale(q) for i,q in zip((g.a,g.b,g.c,g.d,g.e,g.f),
                              (x*x,2*x*y,2*x*z,y*y,2*y*z,z*z))),labels.scalar(0))
                    target = sum(i*i for i in v)*scale**2
                    self.assertGreaterEqual(h.lo,(1-bound)*target)
                    self.assertLessEqual(h.hi,(1+bound)*target)
        # Equal, individually plausible rows lose the signed difference.
        copied = ((7,0,0),(0,7,0),(7,0,0))
        self.assertGreaterEqual(labels.error(g,2,copied,8),1)
