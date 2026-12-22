"""Transport, failures of transport, and byte-for-byte arithmetic records."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import inf
from pathlib import Path
import unittest

import through
import through_digits as lifts
import through_zeros as zeros
from three_fours import file_b, v

DIR = Path(__file__).resolve().parents[1]/"reports/through"


class Crossing(unittest.TestCase):
    def replay(self, f, name):
        out = StringIO()
        with redirect_stdout(out):
            result = f()
        self.assertEqual(out.getvalue(), (DIR/name).read_text())
        return result

    def test_records_and_layers(self):
        self.replay(through.run, "finite.txt")
        with redirect_stdout(StringIO()):
            old, new, image, reflected = through.records()
            k, h = through.kernels()
        self.assertEqual([len(k), len(h), len(k & h)], [5, 5, 1])
        self.assertEqual([through.index(m, 0, 1, 2) for m in range(3)], [2, 2, 0])
        def law(rows):
            return Counter(map(through.digits, rows))
        self.assertEqual(law(old), {(d, d): 1 for d in range(1, 5)})
        self.assertEqual(law(new), {(d, e): 4 for d in range(1, 5) for e in range(5)})
        self.assertEqual(law(image), {(d, 3*d % 5): 1 for d in range(1, 5)})
        self.assertEqual(law(reflected), {(d, e): 1 for d in range(1, 5)
                                         for e in range(5) if e != d})

    def test_pretend_and_discard(self):
        def read(a, b, c=1):
            return tuple(v(t*t*(a+b*t+c*t*t)) for t in (5, 10, 15, 20, 25))
        for k, j in product((0, 1, 5, 25), repeat=2):
            ell = j-k
            self.assertEqual(read(50+125*(k-ell), -15+25*ell),
                             (5+v(k), 5+v(j), 4, 4, 6))
        self.assertEqual(read(0, -5)[:2], (inf, 4))
        self.assertEqual(read(0, -10)[:2], (4, inf))
        self.assertEqual(read(250, -75, 5)[-1], 7)
        self.assertEqual(read(50, 0), (4, 4, 4, 4, 6))
        # Every digit *at* the precision limit can be changed.
        self.assertEqual([v(625+625*i) for i in (0, 4)], [4, 5])

    def test_actual_involution_on_formal_examples(self):
        modulus = 5**8
        def f(t):
            return t*t*(t-5)*(t-10) % modulus
        def rotate(t, beta):
            x = (1+t) % modulus
            return (f(t)+pow(x, beta, modulus)*f(pow(x, -1, modulus)-1))*pow(2, -1, modulus) % modulus
        for beta in range(25):
            for t in (5, 10, 15, 20, 25):
                value = rotate(t, beta)
                self.assertEqual(v(value), 6 if t == 25 else 4)
                self.assertEqual(v((value-f(t)) % modulus), 7 if t == 25 else 4)
                x = t+1
                self.assertEqual(value, pow(x, beta, modulus)*rotate(pow(x, -1, modulus)-1, beta) % modulus)

    def test_lift(self):
        rows = self.replay(lifts.run, "digits.txt")
        self.assertEqual([dict(counts) for _, counts in rows],
                         [{8: 2, 9: 2}, {8: 10, 9: 8, 10: 2}, {8: 50, 9: 40, 10: 8, 11: 2}])
        cs = rows[-1][0]
        for u in (2, -2, 7, 3, 22, -3, 97):
            self.assertEqual(file_b(25*u), (9, False))
        self.assertEqual([v(lifts.evaluate(cs, 8, u)[0]) for u in (2, -2, 7, 3, 22, -3, 97)],
                         [9, 9, 9, inf, 10, 10, inf])  # inf here is v of the RESIDUE
        # Dropping c5 loses a digit precisely where we want to use it.
        self.assertEqual(v(lifts.evaluate(cs[:-1]+[0], 8, 3)[0]), 10)
        with self.assertRaises(ValueError):
            lifts.evaluate(cs, 8, 5)

    def test_change_of_parameter(self):
        mock = [0, 0, 38125, 51250, 46151, 1]
        with redirect_stdout(StringIO()):
            key = lifts.coordinate(mock, 4)
            self.assertEqual(lifts.read_parameter(key, mock, 8), 4)
        self.assertEqual((key[3], key[97], key[22]), (5, 5, 15))
        # Named sites on both branches use ONE common parameter.
        self.assertFalse(any((e-key[3]) % 25 == (e-key[22]) % 25 == 0
                             for e in range(25)))
        for u in key:
            self.assertEqual(Counter(min(11, 9+v(e-key[u])) for e in range(25)),
                             {9: 20, 10: 4, 11: 1})

    def test_folded_correction(self):
        for level in (5, 6, 7, 8):
            h = 5**level
            mod = 5**(level+6)
            for beta in (1, 2601):
                # Twice K, as a sum of powers of X with signed exponents.
                terms = Counter()
                for i in (0, beta-1-h):
                    for j, sign in ((h+1, 1), (h, -1), (1, -1), (0, 1)):
                        terms[i+j] += sign
                folded = Counter()
                for i, a in terms.items():
                    folded[i % h] += a
                    self.assertEqual(terms[beta-i], a)
                self.assertFalse(any(folded.values()))
                self.assertEqual(sum(a*i for i, a in terms.items()), 0)
                for u in (2, 3, 17, 22, 83, 97):
                    y = sum(a*pow(1+25*u, i, mod) for i, a in terms.items())
                    self.assertEqual(y % mod, (2*u*u*5**(level+4)) % mod)

    def test_census(self):
        self.replay(zeros.run, "zeros.txt")
        sites = tuple(map(int, zeros.FILE.read_text().split()))
        for n, expected in ((36, False), (37, True)):
            r, price, j, inside, exact = zeros.band(sites[:n], 35, 152)
            self.assertEqual((len(inside), j, exact), (24, 151, expected))
        self.assertEqual(zeros.band(sites[:37], 76, 77)[3:], ([], True))
        self.assertLess(zeros.charge(sites[0]), r)
        with self.assertRaises(ValueError):
            zeros.remaining(sites[:37]+sites[:1])


if __name__ == "__main__":
    unittest.main()
