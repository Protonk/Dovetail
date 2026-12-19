"""Two checks of which points can occupy the last place."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from unittest import TestCase

from four import BASIS, C, plus, rhs
from last_prime import ORIGIN, PRIMES, add, extend, reduce_point, run

RUN = Path(__file__).resolve().parents[1] / "notes" / "last-prime-run.txt"
GENERATORS = tuple(reduce_point(*p) for p in BASIS)


def factors():
    """For each prime enumerate its group and the kernel of the chosen bit."""
    for i, p in enumerate(PRIMES):
        group = {None} | {(x, y) for x in range(p) for y in range(p)
                          if (y*y-rhs(C, x)) % p == 0}
        doubles = {plus(x, x, p, C) for x in group}
        kernel = doubles
        if p == 17:
            kernel = doubles | {plus(x, GENERATORS[0][i], p, C) for x in doubles}
        yield group, kernel


class LastPrime(TestCase):
    @classmethod
    def setUpClass(cls):
        with redirect_stdout(StringIO()) as output:
            cls.rows = run()
        cls.record = output.getvalue()
        cls.groups, cls.kernels = zip(*factors())

    def test_full_image(self):
        self.assertEqual(self.record, RUN.read_text())
        self.assertEqual(len(self.rows), 43200)
        for group, kernel in zip(self.groups, self.kernels):
            self.assertEqual(len(group), 2*len(kernel))
        for row in product(*self.groups):
            parity = sum(x not in k for x, k in zip(row, self.kernels)) % 2
            self.assertEqual(row in self.rows, parity == 0)

    def test_one_place_at_a_time(self):
        # Before doubling at 13, check the full row of P3 - 3P2.
        negative = tuple((x, -y % p) for (x, y), p in zip(GENERATORS[1], PRIMES))
        r = GENERATORS[2]
        for _ in range(3):
            r = add(r, negative)
        self.assertEqual(r, (None, reduce_point(8, 7)[1], reduce_point(1, 11)[2],
                             reduce_point(2, 16)[3]))
        # In the untransformed coordinates the other three entries are O.
        moves = [((2, 2, 4, -2), (0, 3)), ((2, 6, 0, 2), (0, 6)),
                 ((0, -6, 2, 0), (6, 8)), ((5, 0, 10, 0), (7, 3))]
        for i, (coeffs, expected) in enumerate(moves):
            total = ORIGIN
            for n, point in zip(coeffs, GENERATORS):
                if n < 0:
                    point = tuple((x, -y % p) for (x, y), p in zip(point, PRIMES))
                for _ in range(abs(n)):
                    total = add(total, point)
            target = list(ORIGIN)
            target[i] = reduce_point(*expected)[i]
            self.assertEqual(total, tuple(target))
            self.assertEqual({row[i] for row in extend({ORIGIN}, total)}, self.kernels[i])

    def test_same_counts_other_character(self):
        # Swap the roles of A and B at 17 in an abstract table of tuples.
        doubles = {plus(x, x, 17, C) for x in self.groups[3]}
        b = GENERATORS[1][3]
        alternative = doubles | {plus(x, b, 17, C) for x in doubles}
        self.assertEqual(len(alternative), 12)
        self.assertEqual(len(alternative & self.kernels[3]), 6)
        other = set()
        for row in product(*self.groups):
            bits = sum(x not in k for x, k in zip(row, (*self.kernels[:3], alternative)))
            if bits % 2 == 0:
                other.add(row)
        self.assertEqual(len(other), len(self.rows))
        for i in range(4):
            def omit(row):
                return row[:i]+row[i+1:]
            self.assertEqual(set(map(omit, other)), set(map(omit, self.rows)))
        self.assertIn(GENERATORS[0], self.rows)
        self.assertNotIn(GENERATORS[0], other)

    def test_what_seventeen_reports(self):
        a, b = GENERATORS[0][3], GENERATORS[1][3]
        self.assertEqual((a, b), (reduce_point(7, 7)[3], reduce_point(8, 2)[3]))
        doubles = {plus(x, x, 17, C) for x in self.groups[3]}
        self.assertTrue({a, b}.isdisjoint(doubles))

        def completions(last):
            return {z for x, y, z, w in self.rows if (x, y, w) == (None, None, last)}

        self.assertEqual(completions(a), self.kernels[2])
        self.assertEqual(completions(b), self.groups[2] - self.kernels[2])
        # A single hypothetical odd-parity row would permit every tuple.
        self.assertEqual(len(extend(self.rows, (None, None, None, b))), 86400)
