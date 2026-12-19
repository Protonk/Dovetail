"""Finite controls for the two Sol returns. See notes/witnesses.md."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import factorial
from unittest import TestCase

import anchor
from height import multiplier
from unsigned import CURVES, NOTES, symbols


class Witnesses(TestCase):
    def test_two_meter_readings(self):
        # In units of 2K the first reading is |z|-8. The same interval
        # can identify a magnitude without revealing a numerator or a sign.
        tables = symbols("quadratic-run.txt")
        possible = []
        for n, _ in CURVES:
            table = tables[n][25]
            possible.append({z for z in table.values() if abs(abs(z)-8) <= F(1, 8)})
        self.assertEqual(possible, [{8}, {-8}])
        # For A the same box can be the start of a sequence about zero.
        # Use normalized displacements only, with no curve realization.
        for depth in (0, 1, 12, 100):
            widths = [F(1, 4*2**k) for k in range(depth+1)]
            for d in (0, widths[-1]/4, -widths[-1]/4):
                a, b = abs(-8-d), abs(-8+d)
                self.assertEqual(a+b, 16)
                self.assertTrue(all(abs(a-8) <= w/2 for w in widths))
                self.assertEqual(a == 8, d == 0)
                if d:
                    self.assertGreater(abs(a-8), widths[-1]/8)

    def test_same_anchor(self):
        data = symbols("quadratic-run.txt")
        with redirect_stdout(StringIO()) as output:
            found = anchor.first(data)
        self.assertEqual(output.getvalue(), (NOTES/"anchor-run.txt").read_text())
        self.assertEqual(found, (1, 1, 2, 7))
        tables = [data[n][25] for n, _ in CURVES]
        def totals(paths):
            return tuple(sum(z[a] for a in paths) for z in tables)
        # Independently try ordered lists, including reflected numerators.
        for size in (1, 2, 3):
            self.assertFalse(any(totals(p) == (8, 8) for p in product(tables[0], repeat=size)))
        self.assertEqual(totals(found), (8, 8))
        self.assertEqual(totals((12,)), (8, -8))
        self.assertNotEqual(totals((1, 2, 7)), (8, 8))
        # In units of K a positive displacement on 53771 now refutes A >= 16.
        for h in (F(1, 10**9), 1, 15):
            def readings(paths):
                c = -2*totals(paths)[1]
                return abs(c+h), abs(c-h)
            old = readings((12,))
            new = readings(found)
            self.assertEqual(old[::-1], new)
            self.assertTrue(new[0] < 16 < old[0])
            self.assertEqual(sum(new), 32)

    def test_two_reports(self):
        # The two closed reports certify opposite weak signs one at a time.
        left, right = ((-2, 2), (3, 3))
        def accepts(report, x, strict):
            center, budget = report
            gap = budget - abs(center-x)
            return gap > 0 if strict else gap >= 0
        for x in (-1, 0, 1):
            self.assertEqual(accepts(left, x, False), x <= 0)
            self.assertEqual(accepts(right, x, False), x >= 0)
            self.assertEqual(accepts(left, x, True), x < 0)
            self.assertEqual(accepts(right, x, True), x > 0)
            # With no orientation both nonzero signs are still possible.
            self.assertEqual(accepts(right, x, True) or accepts(right, -x, True), x != 0)

    def test_interior(self):
        prior = F(34, 10**10)
        reports = [(F(-1, 10000), F(324, 1000)), (F(3, 10**12), F(4, 10**12))]
        for k in range(len(reports)+1):
            rows = reports[:k]
            d = min([prior]+[e-abs(r) for r, e in rows])
            self.assertGreater(d, 0)
            for x in (d/2, -d/2):
                self.assertLess(abs(x), prior)
                self.assertTrue(all(abs(x-r) < e for r, e in rows))
                a, b = abs(-16+x), abs(-16-x)
                self.assertEqual(a+b, 32)
                self.assertEqual(a >= 16, x < 0)
                self.assertEqual(b >= 16, x > 0)
        # A further, tighter observation at zero rules out both old rivals.
        rows = reports+[(0, d/4)]
        for x in (-d/2, 0, d/2):
            self.assertEqual(all(abs(x-r) < e for r, e in rows), x == 0)

    def test_first_omitted(self):
        for k in range(2, 8):
            m = 5**k
            j = (m//5+1)//2
            self.assertEqual(multiplier(j-1, m), (4, 0))
            self.assertEqual(multiplier(j, m), (-1, 1))
        # Check the geometric density budget against a finite sum and
        # its exact remainder, with J=3 and a rational surrogate for r.
        r, j, last = F(3, 4), 3, 20
        def tail(start):
            return r**start*(start/(1-r)+r/(1-r)**2)
        partial = sum(n*r**n for n in range(j, last+1))
        self.assertEqual(tail(j), partial+tail(last+1))
        self.assertLess(tail(j+1), partial)

    def test_moments(self):
        # Integration by parts for the even derivatives of W. Test the
        # empty product and two choices of formal zeroth and second moments.
        for mass, second in [(1, 2), (5, 1), (F(2, 3), F(7, 5))]:
            raw = [mass, 0, second]
            def moment(k, derivative):
                if k < derivative:
                    return 0
                return factorial(k)//factorial(k-derivative)*raw[k-derivative]
            ratio = F(second, 2*mass)
            for delta in (F(-2, 5), F(1, 10**12)):
                def shifted(k):
                    return delta*(moment(k, 2)-ratio*moment(k, 4))/(2*mass)
                self.assertEqual([shifted(k) for k in range(5)], [0, 0, delta, 0, 0])
                # Dropping the fourth derivative changes the fourth moment.
                self.assertNotEqual(delta*moment(4, 2)/(2*mass), 0)
        # Derivatives at zero of g(u)/g(0) from exp(-u^2/4).
        def derivative(k):
            return F(factorial(2*k), (-4)**k*factorial(k))
        value = (derivative(1)-derivative(2))/2
        self.assertEqual(value, F(-5, 8))
        self.assertNotEqual(value, F(-7, 16))  # Sol I's reported value

    def test_translated_zeros(self):
        # Each tuple represents the exponent of a prime in m and the
        # corresponding exponent in exp(lambda). The sine sees m/exp(lambda).
        for factors in ((), ((5, 1),), ((5, 4),), ((5, 2), (251, 1), (499, 3))):
            for shifts in product((-1, 0, 1), repeat=len(factors)):
                m, scale = 1, F(1)
                for (q, power), shift in zip(factors, shifts):
                    m *= q**power
                    scale *= F(q)**shift
                for height in (1, F(5, 3)):
                    point = m*height/scale
                    self.assertEqual((point/height).denominator, 1)
                    self.assertGreater(point, 0)
        # A shift by twice log(5) at m=5 need not meet a prescribed zero.
        self.assertNotEqual(F(5, 5**2).denominator, 1)
        # The fourth derivative can consume all of a fourth-order zero.
        def derivatives(power):
            # Multiply a generic truncated series by u^power, then take
            # derivatives of orders zero through four at the origin.
            coeff = [0]*power + [2, -3, 1, 5, 7]
            return [factorial(k)*coeff[k] for k in range(5)]
        self.assertEqual(derivatives(6), [0]*5)
        self.assertNotEqual(derivatives(4)[4], 0)
