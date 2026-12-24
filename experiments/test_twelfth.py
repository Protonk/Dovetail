from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import comb, isqrt
from pathlib import Path
from unittest import TestCase

import chebyshev
import near
import twelfth as t
import twelfth_audit

RECORD = Path(__file__).resolve().parents[1] / "reports" / "exact-cuts" / "checked.txt"


class Twelfth(TestCase):
    @classmethod
    def setUpClass(cls):
        out = StringIO()
        with redirect_stdout(out):
            cls.rows = t.main()
        cls.printed = out.getvalue()

    def test_unpruned(self):
        # Independent signed binomial sums. Even if the cutoff changes or
        # a winning price is skipped, every actual winner must agree.
        failures = {}
        for m in range(1, 4096):
            independent = twelfth_audit.audit(m)
            self.assertEqual(independent, self.rows[m], m)
            for name, group in independent.items():
                target = 3 if name == "quartic" else 1
                for j in group:
                    safe = abs(F(2*j*j, m)-target) <= F(1, 12)
                    self.assertEqual(safe, t.passes(m, target, j))
                    if not safe:
                        failures[name] = m
        self.assertEqual(failures, {"quadratic": 966, "Runge": 1969, "quartic": 3266})
        with self.assertRaises(ArithmeticError):
            twelfth_audit.audit(100, unit=1)

    def test_last_failures(self):
        self.assertEqual(self.printed, RECORD.read_text())
        self.assertEqual(list(self.rows), list(range(1, 4096)))
        for key, last, old, new in (("quadratic", 966, 21, 22),
                                    ("Runge", 1969, 30, 31), ("quartic", 3266, 69, 70)):
            c = t.SHEETS[key][0]
            self.assertFalse(t.passes(last, c, old))
            self.assertEqual(self.rows[last][key], [old])
            self.assertEqual(self.rows[last+1][key], [new])
            self.assertTrue(all(t.passes(m, c, j)
                                for m, j in t.positions(self.rows, key, last+1, 4096)))
            for m in (last, last+1):
                self.assertEqual(self.rows[m], t.winners(m, full=True))
        # Ninety-one successes in a row still leave two failures.
        self.assertTrue(all(t.passes(m, 3, j)
                            for m, j in t.positions(self.rows, "quartic", 3174, 3265)))
        self.assertFalse(t.passes(3265, 3, 69))

    def test_separation(self):
        self.assertEqual(self.rows[4]["quadratic"], self.rows[4]["quartic"])
        for key, (c, _, _) in t.SHEETS.items():
            values = [(F(2*j*j, m), m, j) for m, j in t.positions(self.rows, key, 5, 100)]
            if c == 3:
                self.assertEqual(min(values), (2, 9, 3))
                self.assertEqual(max(values), (F(18, 5), 5, 3))
            else:
                self.assertGreaterEqual(min(values)[0], 0)
                self.assertLessEqual(max(values)[0], F(8, 7))
        self.assertEqual(self.rows[7]["quadratic"], [2])
        self.assertEqual(self.rows[5]["Runge"], [0])

    def test_scores(self):
        # Reuse the original signed responses and actual signal values.
        for m in range(1, 126):
            raw = near.row(m)[0]
            xs = near.radii(m)
            charges = [near.charges(raw, xs, f) for f in
                       (lambda x: 1-x*x, chebyshev.runge, lambda x: 1-x**4)]
            factors = 4*m*m, F(1, 100*m*m), 16*m**4
            for j, row in t.bills(m, full=True):
                key = "P" if j == m else j
                self.assertEqual([F(num, den) for num, den in row],
                                 [cost[key]*k for cost, k in zip(charges, factors)])
            for name, cost in zip(t.SHEETS, charges):
                expected = [m if j == "P" else j for j in near.peaks(cost)]
                self.assertEqual(self.rows[m][name], expected)

    def test_endpoint_and_envelope(self):
        for m in (100, 101, 128, 500):
            A = (2*m-1)**2
            previous = 0
            falling = False
            for j, num, den, _, _ in t.cuts(m, full=True):
                if j == m:
                    continue
                v = F((-1)**j*num, den)
                b = F(m-j, m)*F(comb(2*m, m+j), comb(2*m, m))
                d = F(A, A-4*j*j)
                self.assertGreaterEqual(v, b*d)
                if j+2 <= m:
                    delta = b*(F(A, A-4*(j+1)**2)-d)
                    if falling:
                        self.assertLessEqual(delta, previous)
                    falling = delta < previous
                    previous = delta
                    self.assertLess(v, b*d+delta)
                else:
                    self.assertTrue(falling)
                    last = F((2*m-1)*4**(2*m), 2*comb(4*m, 2*m)) - F(A, 4*m-1)
                    self.assertEqual(v, b*last)
                    self.assertLess(v, b*d+previous)
            self.assertEqual(t.winners(m, full=True), self.rows[m])

    def test_boundaries(self):
        for bad in (0, -1, True, 1.5):
            self.assertRaises(ValueError, t.winners, bad)
        for malformed in ([(2, 3)], [(2, 0)]*3, [(2, -1)]*3, [(2.5, 3)]*3):
            self.assertRaises(ValueError, t.maxima, [(1, malformed)])
        self.assertEqual(len(list(t.cuts(99))), 100)
        self.assertEqual(len(list(t.cuts(100))), isqrt(154)+1)
        # P wins alone on the quartic and ties on the quadratic.
        self.assertEqual(self.rows[1]["quartic"], [1])
        self.assertEqual(self.rows[1]["quadratic"], [0, 1])
        # At m=264, j=11 is exactly a twelfth below one.
        self.assertTrue(t.passes(264, 1, 11))
        self.assertFalse(t.passes(265, 1, 11))
        # Choosing one of two opposite charges could conceal a failure.
        row = [(11, [(2, 3)]*3), (10, [(-4, 6)]*3)]
        hits = t.maxima(row)["quadratic"]
        self.assertEqual(hits, [11, 10])
        self.assertFalse(all(t.passes(264, 1, j) for j in hits))
