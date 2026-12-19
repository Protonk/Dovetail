"""The five groups, the first unequal quadratic digit and the common disc."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import TestCase

import disc
import four
import quadratic
import row
import segments
from companions import count
from reader import prime

NOTES = Path(__file__).resolve().parents[1] / "notes"


def record(name):
    return (NOTES / (name+"-run.txt")).read_text()


def reflection(conductor, h):
    return next(j for j in range(h) if pow(conductor*pow(6, j, 5*h), 4, 5*h) == 1)


class Component(TestCase):
    @classmethod
    def setUpClass(cls):
        with redirect_stdout(StringIO()) as log:
            cls.stein = quadratic.stein_coefficients()
            cls.first, cls.sc = quadratic.run(cls.stein, four.N)
            cls.c = row.coefficients(quadratic.DEEP_SIZE, row.local())
            cls.second, cls.rc = quadratic.run(cls.c[:quadratic.CONTROL_SIZE+1], row.N)
        cls.first_log = log.getvalue()

    def test_curve(self):
        with redirect_stdout(StringIO()) as log:
            c, bounds, small, _, sums = row.run()
        self.assertEqual(log.getvalue(), record("row"))
        self.assertEqual(c, self.c[:len(c)])
        self.assertGreater(bounds[2][0], 0)
        self.assertEqual(set(small.values()), {0})
        self.assertEqual(sums, [4, 4, 4, -16, 4])
        for p in range(3, 3164, 2):
            if prime(p):
                self.assertEqual(c[p], p+1-count(row.CUBIC, p))
        r, s = 41, 331
        self.assertTrue(prime(r) and prime(s) and row.N % r and row.N % s)
        self.assertEqual(c[r], -4)
        self.assertEqual((c[r]**2-4*r) % 5, 2)
        self.assertEqual((s % 5, s+1-c[s]), (1, 340))

    def test_two_layers(self):
        self.assertEqual(self.first_log, record("quadratic"))
        self.assertEqual(self.sc, [0, 0, 0, 0, 11])
        self.assertEqual(self.rc, [0, 0, 0, 0, 1])
        self.assertNotEqual(self.first, self.second)
        for w, conductor in ((self.first, four.N), (self.second, row.N)):
            self.assertEqual([sum(w[j::5]) % 25 for j in range(5)], [21, 21, 21, 16, 21])
            b = reflection(conductor, 25)
            self.assertTrue(all(v == w[(b-j) % 25] for j,v in enumerate(w)))
        self.assertFalse(all(v == self.first[(1-j) % 25] for j,v in enumerate(self.first)))

    def test_fifth_digit(self):
        with redirect_stdout(StringIO()) as log:
            row.local()
            third, coeffs = quadratic.deeper(self.c)
        self.assertEqual(log.getvalue(), record("deeper"))
        self.assertEqual(coeffs, [0, 0, 0, 0, 26])
        with redirect_stdout(StringIO()) as log:
            row.local()
            fourth, fifth, coeffs = segments.run(self.c)
        self.assertEqual(log.getvalue(), record("segments"))
        self.assertEqual(coeffs, [0, 0, 625, 1250, 2401])
        for old, new in zip((self.second, third, fourth), (third, fourth, fifth)):
            h = len(old)
            self.assertEqual(old, [sum(new[j::h]) % h for j in range(h)])
            b = reflection(row.N, len(new))
            self.assertTrue(all(v == new[(b-j) % len(new)] for j,v in enumerate(new)))
        b = reflection(row.N, 3125)
        self.assertEqual(b, 2601)
        self.assertEqual((2*coeffs[3]-(b-2)*coeffs[2]) % 3125, 0)
        self.assertNotEqual((2*coeffs[3]-b*coeffs[2]) % 3125, 0)
        for u, b in ((1, 0), (-1, 1), (2, 7), (36, -3)):
            self.assertEqual(quadratic.quadratic(fifth, u, b), u*u*625 % 3125)
        # Translation matters without the two lower vanishings.
        self.assertNotEqual(quadratic.quadratic([1, 0, 0, 0, 0], shift=2), 0)
        self.assertEqual([x for x in range(5) if (1+x*x) % 5 == 0], [2, 3])
        self.assertEqual([x for x in range(5) if x*x % 5 == 0], [0])

    def test_inconsistent_edges(self):
        omega = segments.period(row.CUBIC, (-25, 5, 17))
        z = {1: {0: 0}}
        for m in range(2, 17):
            z[m], _ = segments.cusp_table(self.c[:520*m+1], m, omega)
        with self.assertRaisesRegex(ValueError, "failed relation|inconsistent segments"):
            segments.complete(z, 1)  # a_2 has the wrong sign
        with self.assertRaisesRegex(ValueError, "unresolved symbol"):
            segments.cusp_table(self.c[:11], 25, omega)

    def test_residual_pair(self):
        # Mod 125 a log at valuation 2 divided by log(6) is known mod 25.
        # The product of two such quotients is known mod 125.
        for a in (50, 175, 300, 425, 550):
            other = (pow(1+a, -1, 3125)-1) % 3125
            self.assertEqual(other % 125, 75)
            self.assertEqual((a//5)*(other//5) % 125, 25)
            # T²(T-a)(T-other) looks like T^4 for four digits.
            self.assertEqual((a*other % 625, (a+other) % 625), (0, 0))
            self.assertEqual(a*other % 3125, 625)
            for n in range(5):
                m = 5**(n+3)
                for t in (a, other):
                    r = pow(1+t, 5**n, m)-1
                    self.assertTrue(r and r % (m//5) == 0)

    def test_disc(self):
        with redirect_stdout(StringIO()) as log:
            disc.run(self.stein, self.c)
        self.assertEqual(log.getvalue(), record("disc"))
        self.assertGreater(disc.dominance([0, 1], 0), 0)
        self.assertLess(disc.dominance([0, 1], 1), 0)
        self.assertLess(disc.dominance([2, 1], 0), 0)
