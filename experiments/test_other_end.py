"""Finite controls for Start at the Other End, independent of the rank theorem."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import comb, factorial
from pathlib import Path
import unittest

import directions
import other_end as e
from other_end_figures import traces
import small
import which_ten as w

PAPER = Path(__file__).resolve().parents[1] / "paper"


def gap(signal, k, x):
    a, b = e.pair(signal, k, x)
    return a-b


def moment(signal, n):
    return sum(m*u**n for u, m in signal)


class Walk(unittest.TestCase):
    def test_first_run(self):
        run = StringIO()
        with redirect_stdout(run):
            e.replay()
        self.assertEqual(run.getvalue(), (PAPER / "other-end-first.txt").read_text())

    def test_the_cut(self):
        rows = list(e.walk())
        self.assertEqual(w.START[0], (-5, 0, -10, 0))
        self.assertEqual(w.MOVES[2], (0, -6, 2, 0))
        self.assertEqual(len(set(rows)), 10)
        self.assertEqual(rows[:2], rows[-2:])
        self.assertTrue(all((a, b, d) == (None, None, (7, 7)) for a, b, _, d in rows))
        local = [r[2] for r in rows]
        self.assertEqual(len(set(local)), 10)
        self.assertEqual(e.cut([local.index(p) for p in local]), [0]*8 + [-10,10])
        self.assertEqual(e.cut(list(range(12))), [0]*10)
        self.assertEqual([(len(w.points(p)), (p+1-len(w.points(p)))**2-p)
                          for p in (13,17)], [(20,23),(24,19)])

    def test_keep_the_half(self):
        self.assertEqual(len(w.points(3)), 7)
        groups = {p:directions.quotient(p) for p in (17,5,11,13)}
        p1, p2 = directions.UNIT[:2]
        u, v, r, d = (3,1,0,1), (2,1,1,0), (0,-3,1,0), w.MOVES[2]
        self.assertEqual(d, tuple(2*i for i in r))

        def row(p, move):
            return groups[p][w.value(p,move)]

        a, b = row(17,p1), row(17,p2)
        self.assertEqual(len({groups[17][None], a, b}), 3)
        self.assertEqual([row(17,q) for q in (u,v,r)], [groups[17][None]]*3)
        for p, bits in ((5,[0,1,1,0,0]), (11,[0,0,1,1,1])):
            self.assertEqual([int(row(p,q) != groups[p][None]) for q in (p1,p2,u,v,r)], bits)
        for p in groups:
            self.assertEqual(row(p,d), groups[p][None])
        for last, size in ((r,8),(d,4)):
            sums = [tuple(i*x+j*y+k*z for x,y,z in zip(p1,p2,last))
                    for i,j,k in product(range(2), repeat=3)]
            self.assertEqual(len({(row(17,q),row(11,q)) for q in sums}), size)

    def test_read_the_return(self):
        # Coefficients in the original four points. In this order the
        # functional of §1 is just half the P3 coefficient.
        start, step = w.START[0], w.MOVES[2]
        end = tuple(a+10*b for a,b in zip(start,step))
        self.assertEqual((F(start[2],2), F(step[2],2), F(end[2],2)), (-5,1,5))
        self.assertEqual(end, tuple(a+10*b for a,b in zip((-25,-70,0,0),(2,1,1,0))))
        self.assertNotEqual(start,end)
        for p in w.SITES:
            self.assertEqual(w.value(p,start), w.value(p,end))


class TwoEnds(unittest.TestCase):
    def test_orientation(self):
        self.assertEqual(e.pair(e.PULSE,1,0), (-1,-1))
        self.assertEqual(e.pair(e.PULSE,1,-1), (1,1))
        self.assertEqual(e.pair(e.PULSE,1,1), (0,0))
        self.assertEqual(e.pair(e.PULSE,2,0), (1,1))
        self.assertEqual(e.pair(e.PULSE,3,0), (F(1,2),F(-1,2)))
        self.assertEqual(e.pair(e.PULSE,4,0), (F(1,6),)*2)
        for j in range(-14,15):
            x = F(j,4)
            self.assertEqual(gap(e.PULSE,3,x), 1)
            self.assertEqual(gap(e.PULSE,4,x), x)
        with self.assertRaises(ValueError):
            e.pair(e.PULSE,0,0)

    def test_only_the_fifth_page(self):
        self.assertEqual([moment(e.TWELVE,j) for j in range(5)], [0,0,24,0,24])
        self.assertEqual([moment(e.TWICE,j) for j in range(5)], [0,0,0,0,24])
        for s in (e.TWELVE,e.TWICE):
            self.assertEqual(e.pair(s,5,0), (F(1,2),F(-1,2)))
        for j in range(-12,13):
            x = F(j,5)
            self.assertEqual(gap(e.TWELVE,5,x), 1+6*x*x)
            self.assertEqual(gap(e.TWICE,5,x), 1)
        self.assertEqual(e.differences(e.TWELVE,5,1,0), (F(13,2),F(1,2)))
        self.assertEqual(e.differences(e.TWICE,5,1,0), (F(11,24),)*2)
        shift = e.SIGNALS["shift"]
        self.assertEqual(e.differences(shift,5,1,0), (F(39,16),)*2)
        self.assertEqual(e.differences(shift,5,2,-1), (F(77,32),F(-307,32)))
        self.assertEqual(gap(shift,4,2)-gap(shift,4,-3), 5*gap(shift,3,0))

    def test_recovery_and_missing_hypothesis(self):
        s = ((F(3,2),1),)
        for j in range(1,7):
            if j>1:
                s = e.convolve(s, ((0,1),(1,-1)))
            self.assertTrue(all(moment(s,k)==0 for k in range(j-1)))
            self.assertEqual(F((-1)**(j-1)*moment(s,j-1),factorial(j-1)), 1)
            for d,h,x in product(range(6), (2,F(-3,2)), (0,F(1,3))):
                a,b = e.differences(s,j+d,d,x,h)
                self.assertEqual((a-b)/h**d, 1)
        bad = ((0,1),)
        a,b = e.differences(bad,5,2,-1)
        self.assertEqual(a-b,F(1,12))
        self.assertEqual(gap(bad,3,0), 0)
        self.assertEqual(e.cut([-1,0,2]), [1])
        with self.assertRaises(ValueError):
            e.differences(e.PULSE,5,2,0,0)

    def test_error_bound_attained(self):
        for d in range(7):
            eps = F(1,100)
            weights = [(-1)**(d-i)*comb(d,i) for i in range(d+1)]
            errors = [(-1)**(d-i)*eps for i in range(d+1)]
            self.assertEqual(sum(w*(v-(-v)) for w,v in zip(weights,errors)), 2**(d+1)*eps)


class LostPages(unittest.TestCase):
    def test_printed_pair(self):
        out = StringIO()
        with redirect_stdout(out):
            e.trial(3, [-1,1])
        self.assertEqual(out.getvalue(), (PAPER / "other-end-rivals.txt").read_text())
        first, second = e.rivals(3, [-1,1], 6)
        self.assertEqual([moment(first,k) for k in range(5)], [0,0,0,0,144])
        self.assertEqual([moment(second,k) for k in range(5)], [0,0,24,0,0])
        self.assertEqual(e.pair(first,5,0), (0,-6))
        self.assertEqual(e.pair(second,5,0), (0,0))

    def test_both_observers_at_arbitrary_sites(self):
        for j in range(1,6):
            for sites in ((0,), (-1,1), (1,1,F(-2,3)), (2,4,3,7,F(1,4))):
                d, n = len(sites), j+len(sites)
                first, second = e.rivals(j, sites, -3)
                for s in (first,second):
                    self.assertTrue(all(moment(s,k)==0 for k in range(j-1)))
                    for x in sites:
                        self.assertEqual(e.pair(s,n,x), (0,3))
                self.assertEqual(gap(first,j,2), 0)
                self.assertEqual(gap(second,j,2), -3*factorial(d))
                self.assertNotEqual(gap(first,n,100), gap(second,n,100))
        with self.assertRaises(ValueError):
            e.rivals(3, [])

    def test_interval_is_not_an_equality_test(self):
        for delta in (F(0), F(1,10**270)):
            s = (tuple((u, (9-delta/12)*w) for u,w in e.TWICE) +
                 tuple((u, delta*w) for u,w in e.PULSE))
            self.assertEqual(gap(s,5,0),9)
            self.assertEqual(gap(s,3,0),delta)
            self.assertEqual(gap(s,4,0),0)
            self.assertEqual(gap(s,4,1),delta)
            self.assertEqual(gap(s,5,1)-gap(s,5,0),delta/2)
            self.assertLess(abs(delta),F(302,10**270))

    def test_misregistration(self):
        self.assertEqual(gap(e.TWICE,3,0),0)
        a,b = e.differences(e.TWICE,4,1,-2,2)
        c,d = e.differences(e.TWICE,4,1,0,2)
        self.assertEqual((a,b,c,d),(F(2,3),F(2,3),F(-2,3),F(-2,3)))


class On389(unittest.TestCase):
    def test_figure_against_finer_grid_and_enclosure(self):
        sites = [-2,-1,0,1,2]
        trial = list(traces(sites))
        finer = list(traces(sites,800,160,7))
        sign, weights = small.coefficients(389,1,-2,48)
        self.assertEqual(sign,1)
        lo,hi = small.enclosure(389,weights,2)
        self.assertLessEqual(F(743782,10**6), 2*lo)
        self.assertGreaterEqual(F(775164,10**6), 2*hi)
        for (x,l,r),(_,ll,rr) in zip(trial,finer):
            for a,b in zip(l+r,ll+rr):
                self.assertAlmostEqual(a,b,places=9)
            c = l[2]-r[2]
            self.assertLess(2*lo, c)
            self.assertLess(c, 2*hi)
            self.assertAlmostEqual(l[0],r[0],places=9)
            self.assertAlmostEqual(l[1],r[1],places=9)
            self.assertAlmostEqual(l[3]-r[3],x*c,places=9)
        self.assertAlmostEqual(trial[2][1][3],0.27824,places=5)
        with self.assertRaises(ValueError):
            list(traces([0.001]))
