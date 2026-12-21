import unittest
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from pathlib import Path
import re

import gram_height as gh
import one_height as one
import three_visits as t
from other_end import SIGNALS, pair
from which_ten import P, SITES
import prepare_walk as prep
from prepare_walk import rational


class Visits(unittest.TestCase):
    def test_first_runs(self):
        root = Path(__file__).resolve().parents[1]/'reports/sol-20'
        for name, module in [('first', t), ('height', one)]:
            out = StringIO()
            with redirect_stdout(out):
                module.trial()
            self.assertEqual(out.getvalue(), (root/(name+'.txt')).read_text())

    def test_exact_returns(self):
        self.assertEqual([t.period(p) for p in t.PLACES], [1,1,10,1,14])
        for bad in [2, 9, 117223]:
            with self.assertRaises(ValueError):
                t.period(bad)
        for places, m in [(SITES, 10), (t.PLACES, 70)]:
            self.assertEqual(len({t.record(1, n, places) for n in range(m)}), m)
            for n in range(m+1):
                self.assertEqual(t.record(1, n, places), t.record(m+1, n, places))
        self.assertNotEqual(t.record(1, 1), t.record(11, 1))
        self.assertEqual(t.decode(t.record(1, 1), 1, 70).steps, (1,))
        self.assertEqual(t.decode(t.record(1, 1), 1, 71).steps, (1,71))

    def test_two_questions(self):
        self.assertEqual(t.decode(t.record(35, 1), -35, 35), ((-35,35), (245000,)))
        self.assertEqual(t.decode(t.record(36, 1), -34, 36),
                         ((-34,36), (231200,259200)))
        self.assertEqual(t.decode(t.record(35, 1), -33, 35).steps, (35,))
        self.assertEqual(t.decode(t.record(35, 1), -34, 34), ((), ()))
        for n in [0,10,20]:
            self.assertEqual(t.record(-3, n), t.record(4, n))
        self.assertEqual(t.decode(t.record(4, 10), -4, 4, 10).steps, (-3,4))
        self.assertNotEqual(t.multiplier(-3), t.multiplier(4))

    def test_intervals(self):
        for m, h in product(range(1, 13), range(1, 13)):
            e = t.effective(m,h)
            self.assertEqual(e, next(i for i in range(1,m+1) if i*h % m == 0))
            for a, width in product(range(-m,2), range(m+3)):
                domain = range(a,a+width+1)
                states = {(h*k % m) for k in domain}
                pairs = {(h*k % m, k*k) for k in domain}
                self.assertEqual(len(states) == len(domain), width < e)
                self.assertEqual(len(states) == len(pairs),
                                 width < e or (width == e and 2*a == -width))

    def test_signal(self):
        for signal in SIGNALS.values():
            def gap(x):
                left, right = pair(signal, 5, x)
                return left-right
            l, r = pair(signal, 3, 0)
            for step in [-3, 1, F(1, 2)]:
                self.assertEqual(t.measure(gap, step, 1), step*step*(l-r))
        # A single impulse has nonzero mass and the identity breaks.
        self.assertNotEqual(t.measure(lambda x: F(x**4, 24), 1, 1), 0)

    def test_calibration(self):
        self.assertEqual(t.measure(lambda x: 3*x+5, 11), 0)
        for c in [1, F(3, 4)]:
            for k in [-11, 0, 1]:
                self.assertEqual(t.measure(lambda x: 7-2*x+c*x*x, k), c*200*k*k)
        self.assertEqual(t.measure(lambda x: x*x, 11), t.measure(lambda x: 121*x*x, 1))
        self.assertEqual(t.measure(lambda x: x % 10, 11), 0)

    def test_polarization(self):
        self.assertEqual(gh.K, 24)
        for k in [-1, 0, 1, 2]:
            x, _ = rational(t.add(t.S, t.scale(k, t.D)))
            direct = gh.height(x, 3).scale(2)
            gram = one.reading(k)
            self.assertLessEqual(max(direct.lo, gram.lo), min(direct.hi, gram.hi))
        for j in (2,3,4,5,6):
            a, b, c = one.ruler(j)
            self.assertEqual(one.separation(b, c)[1] > 0, j >= 4)
        a, b, c = one.ruler(5)
        self.assertTrue(-203 < b.lo <= b.hi < -197 and 125 < c.lo <= c.hi < 128)
        self.assertLess(one.reading(35).hi, one.reading(-35).lo)
        self.assertEqual(one.reading(35, start=(0,)*4), one.reading(-35, start=(0,)*4))

    def test_printed_six_heights(self):
        text = (Path(__file__).resolve().parents[1]/'paper/how-deep.md').read_text()
        table = text.split("## 18. How much of one reading?")[1].split("Use §8")[0]
        # Each row gives the input interval and all three expansion weights.
        rows = [tuple(map(int, re.findall(r"-?\d+", line.split("|", 2)[2])))
                for line in table.splitlines() if line.startswith("| $P_")]
        a, c, together = map(one.coefficients, (t.S, t.D, t.add(t.S,t.D)))
        expected = [(lo, x, z-x-y, y, hi) for (lo,hi), x,y,z in
                    zip((v.units(6) for v in one.inputs(5)), a,c,together)]
        self.assertEqual(rows, expected)
        lo, hi = (sum(min(w*l, w*u) for l, _, w, _, u in rows),
                  sum(max(w*l, w*u) for l, _, w, _, u in rows))
        self.assertTrue(-203*10**6 < lo < hi < -197*10**6)

    def test_window(self):
        for lo, step in [(256,0), (192,1), (576,-1)]:
            result, = one.decode(lo, lo+64)
            self.assertEqual((result.step, result.contained), (step, True))
        self.assertEqual(one.decode(0, 64), [])
        result, = one.decode(281, 281, last=5)
        self.assertFalse(result.contained)
        self.assertEqual(one.decode(281, 281, last=6), [])
        with self.assertRaises(ValueError):
            one.decode(192, 320)
        # With an arbitrary wider window two well separated instructions can fit.
        for k in (0,1):
            v = one.reading(k)
            self.assertTrue(192 < v.lo <= v.hi < 320)

    def test_promise(self):
        for lo in (161900, 162200):
            answer, = one.decode(lo, lo+64, last=None)
            self.assertEqual((answer.step, answer.contained), (-35, False))
        self.assertEqual(one.decode(161900, 161964, last=6), [])
        answer, = one.decode(162200, 162264, last=8)
        self.assertEqual((answer.step, answer.contained), (-35, True))
        self.assertTrue(162211 < answer.height.lo <= answer.height.hi < 162237)

    def test_hidden_departure(self):
        out = StringIO()
        with redirect_stdout(out):
            one.departure()
        first = Path(__file__).resolve().parents[1]/'reports/sol-20/departure.txt'
        self.assertEqual(out.getvalue(), first.read_text())
        start = t.scale(84,t.S)
        for n in range(4):
            point = t.add(start, t.scale(35*n,t.D))
            for p in t.PLACES:
                self.assertIsNone(t.reduce_at(p,start))
                self.assertEqual(t.reduce_at(p,point), t.reduce_at(p,t.scale(-1,point)))
            self.assertEqual(one.reading(35*n, start=start),
                             one.reading(-35*n, start=t.scale(-1,start)))
        for j in (7,8):
            _, b, c = one.ruler(j, start=start)
            ratio, gap = one.separation(b,c)
            if j == 7:
                self.assertTrue(ratio.lo < 133 < ratio.hi)
            else:
                self.assertTrue(F(13284,100) < ratio.lo <= ratio.hi < F(13292,100))
                self.assertGreater(gap, 10)

    def test_choose_before_departure(self):
        out = StringIO()
        with redirect_stdout(out):
            prep.trial()
        first = Path(__file__).resolve().parents[1]/'reports/sol-20/short.txt'
        self.assertEqual(out.getvalue(), first.read_text())
        self.assertIsNone(prep.prepare(None, last=7))
        self.assertEqual(prep.prepare(None)[0], 'P+84S')
        self.assertEqual(prep.prepare(P[1])[0], 'P')
        with self.assertRaises(ValueError):
            prep.prepare((0,0))
        for p in (None, *P):
            d = rational(t.D)
            # Independent check against a direct height of P+D at low precision.
            direct = prep.height(prep.plus(p,d), 2) - prep.height(p, 2) - prep.height(d, 2)
            v = prep.linear_term(p,5)
            self.assertLessEqual(max(direct.lo, v.lo), min(direct.hi, v.hi))
            name, stage, z, low, high = prep.prepare(p)
            self.assertLess(low.hi, -5)
            self.assertGreater(high.lo, 5)
