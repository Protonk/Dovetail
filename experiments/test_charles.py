"""Recompute the two dated readings, Fable's board and the wrong sign."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import comb
from pathlib import Path
from shutil import which
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase

import charles
import contrast
import join
from companions import count, plus
from four import BASIS, C, N, curve, tests
from reader import prime
import second_digit

HERE = Path(__file__).resolve().parent
RECORDS = HERE.parent / "reports/fable-01"


def traces():
    if not which("cc"):
        return None  # Same counts by direct polynomial evaluation, much slower.
    with TemporaryDirectory() as d:
        exe = Path(d) / "traces"
        subprocess.run(["cc", "-O3", "-std=c99", str(HERE / "traces.c"), "-o", str(exe)],
                       check=True)
        return subprocess.check_output([str(exe)], text=True).splitlines()


def grouped(p, z):
    return [sum(z[pow(a, p, p*p)*pow(1+p, j, p*p) % (p*p)] for a in range(1, p))
            for j in range(p)]


def hecke(p, ap, m, z):
    return all(sum(z[m*p][a+j*m] for j in range(p)) ==
               ap*v - (0 if m == p else z[m//p][a % (m//p)])
               for a, v in z[m].items())


def paired(m, z):
    return all(v == z[m-a] == z[pow(N*a, -1, m)] for a, v in z.items())


class Charles(TestCase):
    @classmethod
    def setUpClass(cls):
        with redirect_stdout(StringIO()) as second:
            c = second_digit.checked_coefficients(traces())
            again, last, cls.weights = second_digit.calculate(c)
        cls.second = second.getvalue()
        cls.c = c[:charles.M+1]
        with redirect_stdout(StringIO()) as first:
            curve()
            cls.z = charles.calculate(cls.c)
        cls.first = first.getvalue()
        cls.again = again
        cls.z[343] = last

    def test_frozen(self):
        self.assertEqual(self.first, (RECORDS / "first-run.txt").read_text())
        self.assertEqual(self.second, (RECORDS / "second-run.txt").read_text())
        self.assertEqual(self.z[49], self.again)

    def test_centered_log_weights(self):
        with redirect_stdout(StringIO()) as recorded:
            print(*self.second.splitlines()[:2], sep="\n")
            difference, total = contrast.run(self.c, N)
            contrast.run(join.coefficients(), join.N)
        self.assertEqual(recorded.getvalue(), (HERE.parent / "notes/contrast-run.txt").read_text())
        self.assertGreater(difference[0], 185)
        self.assertTrue(total[0] < 0 < total[1])
        self.assertLess(max(map(abs, total))/80, F(34, 10**10))
        # Check the difference on a second mesh, including the unweighted equality.
        v = contrast.DIFFERENCE
        lo, hi, _ = contrast.integrate(self.c, N, v, order=0, mesh=10)
        self.assertTrue(lo < 0 < hi)
        lo, hi, _ = contrast.integrate(self.c, N, v, mesh=10)
        self.assertLess(max(lo, difference[0]), min(hi, difference[1]))

    def test_local_inputs(self):
        self.assertEqual(len(tests(BASIS)), 15)
        orders = []
        for x, y in BASIS:
            point = (4*x % 5, 4*(2*y+x) % 5)
            s = None
            for k in range(1, 11):
                s = plus(s, point, 5, C)
                if s is None:
                    orders.append(k)
                    break
        self.assertEqual(orders, [5, 10, 10, 5])
        self.assertEqual([count(C, p) for p in (3, 5, 7)], [7, 10, 13])
        for p, r, u in [(5, 3, 71), (7, 5, 197)]:
            self.assertTrue(all(prime(q) and N % q for q in (p, r, u)))
            self.assertNotEqual(self.c[p] % p, 0)
            self.assertNotIn((self.c[r]**2-4*r) % p, {x*x % p for x in range(p)})
            self.assertEqual((u % p, self.c[u] % p), (1, 2))
            self.assertNotEqual(count(C, u) % (p*p), 0)

    def test_hecke_and_lifts(self):
        for m, row in self.z.items():
            self.assertTrue(paired(m, row))
        for p in (5, 7):
            self.assertEqual(sum(self.z[p].values()), 0)
            self.assertTrue(hecke(p, self.c[p], p, self.z))
        self.assertTrue(hecke(7, self.c[7], 49, self.z))
        self.assertEqual(grouped(5, self.z[25]), [4, 4, 4, -16, 4])
        self.assertEqual(grouped(7, self.z[49]), [8, 8, -20, 8, 8, -20, 8])
        # Compute level 49 from the table with α mod 49, then compare grouped lifts.
        expected = [v*pow(4*16**2, -1, 49) % 49 for v in grouped(7, self.z[49])]
        self.assertTrue(all(v == 0 for v in self.z[7].values()))
        self.assertEqual([sum(self.weights[j::7]) % 49 for j in range(7)], expected)
        self.assertEqual([sum(w*comb(j, k) for j, w in enumerate(self.weights)) % 49
                          for k in range(7)], [0, 0, 0, 0, 21, 7, 39])

    def test_doctored_tables(self):
        def change(changes):
            row = self.z[25].copy()
            for a, v in changes.items():
                row[a] = row[25-a] = v
            self.assertTrue(paired(25, row))
            return row
        self.assertFalse(hecke(5, -4, 5, {5: self.z[5], 25: change({12: 10})}))
        for changes, expected in [
                ({7: 14, 8: 14, 12: 4}, [0, 0, 4, 3, 1]),
                ({7: 10, 8: 10, 2: 14, 3: 14, 12: 16}, [0]*5)]:
            row = change(changes)
            self.assertEqual(sum(row.values()), 0)
            self.assertTrue(hecke(5, -4, 5, {5: self.z[5], 25: row}))
            self.assertEqual(charles.polynomial(5, -4, self.z[5], row)[1], expected)
            self.assertNotEqual(row, self.z[25])

    def test_wrong_sign_and_early_cutoff(self):
        omega = charles.period()
        with redirect_stdout(StringIO()):
            wrong = charles.symbol_boxes(self.c, 25, omega, sign=-1)
            lo, hi = wrong[1]
            self.assertTrue(F(-2987303, 10**6) < lo < hi < F(-2987302, 10**6))
            self.assertEqual(wrong[6], (-hi, -lo))
            with self.assertRaisesRegex(ValueError, "unresolved symbol"):
                charles.symbols(self.c[:1000], 25, omega)

    def test_cyclotomic_control(self):
        for p in (5, 7):
            # Φ_p(1+T) has a unit in degree p−1 and only a residue zero at 0.
            phi = [comb(p, k+1) for k in range(p)]
            self.assertEqual([c % p for c in phi], [0]*(p-1)+[1])
            self.assertEqual(phi[0], p)
            # Multiplying by T⁴ keeps the cyclotomic zero but moves the unit.
            shifted = [0]*4 + phi
            self.assertFalse(any(shifted[:4]))
            self.assertEqual(shifted[p-1] % p, 0)
