"""Controls for the three readings of the bill."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd
from pathlib import Path
from unittest import TestCase

import counter_bill as bill
from prepare_walk import plus
from split import MODELS, measure, price

DATA = Path(__file__).resolve().parents[1]/"reports/counter"


class CounterBill(TestCase):
    def test_first_records(self):
        for name, run in [("plane.txt", bill.survey), ("first.txt", bill.report)]:
            output = StringIO()
            with redirect_stdout(output):
                run()
            self.assertEqual(output.getvalue(), (DATA/name).read_text())

    def test_precision(self):
        d4, costs4 = bill.comparison(4)
        self.assertLess(costs4[0].lo, d4.hi)
        self.assertLess(d4.lo, costs4[0].hi)
        d5, costs5 = bill.comparison(5)
        self.assertLess(d5.hi, min(c.lo for c in costs5))
        # A legal replacement really exists at a higher price. It matches
        # S modulo doubles, while the old U belongs to a different plane.
        p, q = bill.BASIS[:2]
        t = plus(p, (q[0], -q[0]-q[1]))
        self.assertEqual(t, (3, 7))
        self.assertEqual(plus(t, plus(q, q)), bill.S)
        legal = bill.square(bill.S, t, 5)
        self.assertEqual(legal.units(6), (1101075, 1120218))
        self.assertGreater(legal.lo, d5.hi)
        self.assertLessEqual(legal.lo, costs5[0].hi)
        self.assertLessEqual(costs5[0].lo, legal.hi)
        # Without independence two identical columns would cost zero.
        repeated = measure(MODELS[234446], bill.S, bill.S)
        self.assertEqual(price(repeated, 1, 1), "dependent")

    def test_which_residues(self):
        for m, n in product(range(1, 12), repeat=2):
            for r in range(n):
                seen = {(r+m*k) % n for k in range(n)}
                self.assertEqual(seen, {s for s in range(n) if (s-r) % gcd(m, n) == 0})
        # In a proper image (even residues modulo six), not every increment
        # allowed by the two moduli can be realized.
        self.assertNotIn(1, {(2*k) % 6 for k in range(6)})

    def test_lost_spacing(self):
        def triple(a, b, c, t, h):
            return tuple(a+b*u+c*u*u for u in (t-h, t, t+h))

        def bend(v):
            return v[0]-2*v[1]+v[2]

        for x, h in product((-2, 0, 2), (1, 2, -3)):
            f = triple(7, -9, x, 5, h)
            area = triple(0, 0, 2, -4, -h)
            self.assertEqual(bend(f), 2*x*h*h)
            self.assertEqual(bend(area) <= abs(bend(f)), 2 <= abs(x))
            self.assertEqual(bend(area) <= F(1, 2)*abs(bend(f)), 2 <= F(1, 2)*abs(x))
            for k in (1, -2, 3):
                d = bend(triple(-1, 1, 2, 0, k))
                self.assertEqual(h*h*d <= k*k*abs(bend(f)), 2 <= abs(x))
        # Same three replies, different price verdicts at rate one.
        gap = triple(0, 0, 1, 0, 2)
        offers = [(triple(0, 0, a, 0, k), a <= abs(1)) for a, k in [(1, 2), (4, 1)]]
        self.assertEqual(offers, [(gap, True), (gap, False)])
        # At stride zero both differences vanish regardless of price.
        self.assertEqual(bend(triple(0, 0, 4, 3, 0)), 0)
