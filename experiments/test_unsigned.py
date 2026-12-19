"""Checks for the two equations and the precise limits of the observations."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd
from unittest import TestCase

import unsigned as u


class LaterReports(TestCase):
    def test_replay(self):
        with redirect_stdout(StringIO()) as buf:
            u.run()
        self.assertEqual(buf.getvalue(), (u.NOTES / "unsigned-run.txt").read_text())
        records = [tuple(map(int, line.split())) for line in
                   (u.NOTES / "unsigned-scan.txt").read_text().splitlines()]
        self.assertEqual([t[0] for t in records], list(u.candidates()))
        self.assertEqual(len(records), 648)
        self.assertFalse(any(2 in t[1:] for t in records))
        for q, a, b in records[:3] + records[-1:]:
            self.assertEqual((a, b), u.traces(q))

    def test_multiplicity_and_first_lift(self):
        for n, table in u.symbols("quadratic-run.txt").items():
            for a in table[25]:
                summed = sum(table[125][a+25*j] for j in range(5))
                self.assertEqual(summed, -4*table[25][a]-table[5][a % 5])
            if n == u.row.N:
                large = u.symbols("deeper-run.txt")[n][625]
                for a in table[125]:
                    summed = sum(large[a+125*j] for j in range(5))
                    self.assertEqual(summed, -4*table[125][a]-table[25][a % 25])
        # Using the fivefold multiplicity one level early spoils both receipts.
        for lower, first, second in [(-54, 16, -10), (-10, 0, 10)]:
            self.assertEqual(-4*first-lower, second)
            self.assertNotEqual(u.advance(lower, first), second)

    def test_recovery(self):
        self.assertEqual([u.square_numerator(10, 40, d) for d in (110, 210)], [0, 32000])
        for a, b in product(range(-20, 21), repeat=2):
            c = u.advance(a, b)
            d = u.advance(b, c)
            self.assertEqual(u.square_numerator(abs(b), abs(c), abs(d)), 125*a*a)
        # These are the actual signed inputs, even with c exposed.
        self.assertEqual({u.advance(a, b) for a, b in [(16, -10), (0, 10)]}, {-40})

    def test_two_permutations_of_the_lifts(self):
        # For an exceptional numerator a+j*m divisible by q the new path
        # reduces to (a/q mod m)/m. Check both that map and multiplication by q.
        m = 625
        group = Counter(a+125*j for a in u.PATHS for j in range(5))
        for q in (251, 499, 751, 7):
            def folded(seq):
                return Counter(min(a % m, -a % m) for a in seq)
            exceptions = []
            for a in group.elements():
                j = -a*pow(m, -1, q) % q
                self.assertEqual((a+j*m) % q, 0)
                exceptions.append((a+j*m)//q)
            for image in (exceptions, [q*a for a in group.elements()]):
                self.assertEqual(folded(group.elements()) == folded(image), q != 7)

    def test_two_trace_rows(self):
        traces = [u.traces(q) for q in (251, 499, 751)]
        self.assertEqual(u.weights(traces), (111, 56, 2))
        for row in zip(*traces):
            for w in ((111,56,2), (111,56,1), (1,0,0)):
                factor = sum(c*(a-2) for c, a in zip(w, row))
                self.assertEqual(factor == 0, w == (111,56,2))
            # Dropping the exceptional path's height change or ignoring
            # the omitted path gives the wrong second-moment coefficient.
            self.assertNotEqual(sum(c*(a-1) for c, a in zip((111,56,2), row)), 0)
        with self.assertRaises(ValueError):
            u.weights([(3,3), (4,4), (5,5)])

    def test_formal_shift(self):
        # Common change per unit path. At good prime q the first level
        # has q-1 children and each subsequent level has q.
        for n, cubic in u.CURVES:
            def prime_power(q, k):
                ap = q+1-u.count(cubic, q)
                seq = [F(1), F(ap-2, q-1)]
                for _ in range(1, k):
                    seq.append((ap*seq[-1]-seq[-2])/q)
                return seq[k]

            self.assertEqual([prime_power(5,k) for k in range(4)],
                             [1, F(-3,2), 1, F(-1,2)])
            for q in (251, 499, 751):
                self.assertEqual(gcd(q,n), 1)
                t = prime_power(q,1)
                for k in range(1, 4):
                    self.assertEqual(5*t*prime_power(5,k+1),
                                     t*(-4*prime_power(5,k)-prime_power(5,k-1)))
            self.assertEqual(sum(w*(q-1)*prime_power(q,1)
                                 for w,q in zip((111,56,2), (251,499,751))), 0)

    def test_constant_total(self):
        # Synthetic offsets. Knowing the sum does not imply both reached.
        for anchor in (-16, 16):
            for drift in (0, F(1, 100000), -3, 16, 17):
                a, b = abs(anchor+drift), abs(anchor-drift)
                self.assertEqual(a+b == 32, abs(drift) <= 16)
                if abs(drift) <= 16:
                    self.assertEqual(abs(a-b), 2*abs(drift))
                    self.assertEqual(min(a,b) >= 16, drift == 0)
