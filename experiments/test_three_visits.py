import unittest
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from pathlib import Path

import gram_height as gh
import one_height as one
import three_visits as t
from other_end import SIGNALS, pair
from which_ten import P, SITES


def plus(a, b):
    """Independent chord calculation over Q, on the original equation."""
    if a is None or b is None:
        return b if a is None else a
    x, y = a
    u, v = b
    if x == u and y+v+x == 0:
        return None
    m = F(3*x*x-2*x-79-y, 2*y+x) if x == u else F(y-v, x-u)
    z = m*(m+1)+1-x-u
    w = m*(x-z)-y-z
    assert w*w+z*w == z**3-z*z-79*z+289
    return z, w


def rational(row):
    point = None
    for n, (x,y) in zip(row, P):
        for _ in range(abs(n)):
            point = plus(point, (x, y if n >= 0 else -x-y))
    return point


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
