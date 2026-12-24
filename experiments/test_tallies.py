"""Exhaustive finite checks and failures of the hypotheses in reports/tallies."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import ceil, floor, lcm
from pathlib import Path
from unittest import TestCase

import again
import tallies as t


class Books(TestCase):
    def test_record(self):
        with redirect_stdout(StringIO()) as out:
            t.run()
        first = Path(__file__).resolve().parents[1]/"reports/tallies/first.txt"
        self.assertEqual(out.getvalue(), first.read_text())

    def test_all_returns(self):
        # The first label has two histories. Both books include all four.
        truths = (1, 1, 2, 3)
        weights = {1: 3, 2: 4, 3: 9}
        for replies in product(weights, repeat=4):
            pairs = tuple(zip(truths, replies))
            books = t.Books(pairs, weights)
            e, f = books.ordinary, books.weighted
            loss = sum((weights[x]-weights[y])**2 for x, y in pairs)
            self.assertEqual(t.score(books), loss)
            self.assertEqual(loss == 0, truths == replies)
            self.assertEqual(not any(e.values()) and not any(f.values()), loss == 0)
        with self.assertRaises(ValueError):
            t.Books([(1, 2)], {1: 1, 2: 1})
        with self.assertRaises(ValueError):
            t.Books([(1, 2)], {1: 1})
        with self.assertRaises(ValueError):
            t.Books([(0, 1)], {False: 1, True: 2})
        with self.assertRaises(ValueError):
            t.Books([(False, True)], {0: 1, 1: 2})

    def test_one_bit_per_record(self):
        weights = {False: 1, True: 2}

        def count(pairs, mark):
            books = t.Books(((mark(x), mark(y)) for x, y in pairs), weights)
            e, f = books.ordinary, books.weighted
            self.assertFalse(any(e.values()))
            return t.score(books)

        # Each first-visit answer has two positions of opposite parity.
        circle = [(x, y) for group in ((0, 1), (53, 54))
                  for x, y in product(group, repeat=2)]
        self.assertEqual(count(circle, lambda x: bool(x % 2)), 4)

        def mark(k):
            return 1 <= k <= 5

        for column, expected in zip(again.columns(), (8, 10)):
            pairs = [(x, g[i % len(g)]) for g in again.fibres(column)
                     for x, i in product(g, range(2))]
            self.assertEqual(len(pairs), 20)
            self.assertEqual(count(pairs, mark), expected)
            self.assertEqual(sum(x != y for x, y in pairs), expected)
        # The final drawer is too large for the same mark to separate it.
        pairs = list(product(range(10), repeat=2))
        self.assertEqual(count(pairs, mark), 50)
        self.assertEqual(sum(x != y for x, y in pairs), 90)

    def test_switching_tables(self):
        # A common record. Each clerk ignores the truth and exhausts six tickets.
        weights = {1: 1, 2: 2}
        first = list(product(weights, (1, 1, 1, 2, 2, 2)))
        second = list(product(weights, (1, 1, 2, 2, 2, 2)))
        one, two = t.Books(first, weights), t.Books(second, weights)
        weights[2] = 99
        self.assertEqual((t.score(one), t.score(two)), (6, 6))
        # Substitution would give a spurious zero.
        self.assertFalse(any(one.ordinary.values()) or any(two.weighted.values()))
        with self.assertRaises(TypeError):
            t.score(one.ordinary, two.weighted, one.weights)
        with self.assertRaises(TypeError):
            one.weighted[1] = 0

    def test_gaps_and_pins(self):
        files = [(again.gap(h, 3, 0), 2*again.gap(h, 5, 1)) for h in again.FILES]
        weights = {F(12): 1, F(24): 2}
        books = t.Books(files, weights)
        e, f = books.ordinary, books.weighted
        self.assertFalse(any(e.values()))
        self.assertEqual(f, {12: 1, 24: -1})
        self.assertEqual(t.score(books), 2)
        pins = tuple(t.pin_trials())
        self.assertEqual({x for x, _ in pins}, set(again.STRIPS))
        self.assertEqual(len(pins), 20)
        self.assertTrue(all(abs(x-82) == abs(y-82) for x, y in pins))
        self.assertTrue(all((x != y) == ((x <= 76) != (y <= 76)) for x, y in pins))
        labels = {q: (q-28)//12+1 for q in again.STRIPS}
        books = t.Books(pins, labels)
        e, f = books.ordinary, books.weighted
        self.assertFalse(any(e.values()))
        self.assertEqual(t.score(books), 330)
        weights = {False: 1, True: 2}
        books = t.Books(((x > 82, y > 82) for x, y in pins), weights)
        e, f = books.ordinary, books.weighted
        self.assertFalse(any(e.values()))
        self.assertEqual((f[False], f[True]), (5, -5))
        self.assertEqual(t.score(books), 10)

    def test_which_column_decides_the_copies(self):
        # Vary the two error counts independently. Weighting a whole trial
        # by its reply exchanges the two roles. Weighting the columns
        # separately destroys all dependence on how they were paired.
        for a, b in product(range(6), repeat=2):
            trials = [(1, 2)]*a + [(2, 1)]*b
            s = sum((y == 1) - (x == 1) for x, y in trials)
            true = sum(x*((y == 1) - (x == 1)) for x, y in trials)
            reply = sum(y*((y == 1) - (x == 1)) for x, y in trials)
            self.assertEqual(2*true-3*s, a+b)
            self.assertEqual(3*s-2*reply, a+b)
        for trials in ([(1, 1), (2, 2)]*10, list(product((1, 2), repeat=2))*5):
            for column in zip(*trials):
                self.assertEqual([column.count(k)*k for k in (1, 2)], [10, 20])


class Mixtures(TestCase):
    def test_integer_realizations(self):
        for den in range(1, 25):
            for num in range(den+1):
                p = F(num, den)
                ab, only_a = t.best_rows(p)
                # Realize both rows with D tickets per history.
                d = lcm(*(r.denominator for r in ab+only_a))
                self.assertEqual(sum(ab), 1)
                self.assertEqual(sum(only_a), 1)
                a, b, c = (int(d*r) for r in ab)
                x, y, z = (int(d*r) for r in only_a)
                self.assertEqual((a+b+c, x+y+z, c, x), (d, d, 0, 0))
                columns = [(den+num)*u+(2*den-num)*v
                           for u, v in ((a, x), (b, y), (c, z))]
                self.assertEqual(columns, [den*d]*3)
                hits = den*a + num*b + (den-num)*y + den*z
                self.assertEqual(F(hits, 3*den*d), t.best_match(p))
                self.assertGreaterEqual(t.best_match(p), F(5, 9))
                self.assertEqual(t.best_match(p) == F(5, 9), 2*num == den)

    def test_seven_slip_tables(self):
        # The existing simulation supplies independent counts for each ending.
        pooled = both = 0
        for (ab, only_a), ((left, good_left), (right, good_right)) in again.tables():
            rows = tuple(tuple(F(i, 6) for i in row) for row in (ab, only_a))
            passed = []
            for p in (F(1, 4), F(1, 2), F(3, 4)):
                totals, match = t.pooled(p, *rows)
                self.assertEqual(totals, tuple((p*i+(1-p)*j)/18 for i, j in zip(left, right)))
                self.assertEqual(match, (p*good_left+(1-p)*good_right)/18)
                if totals == (F(1, 3),)*3:
                    passed.append(p)
                    price = (1-p)*rows[1][0]/(1+p) + p*rows[0][2]/(2-p)
                    self.assertEqual(match + price, t.best_match(p))
                    self.assertLessEqual(match, t.best_match(p))
            if F(1, 2) in passed:
                pooled += 1
            if len(passed) >= 2:
                both += 1
                self.assertEqual(ab, (2, 2, 2))
                self.assertEqual(only_a, (2, 2, 2))
        self.assertGreater(pooled, 1)
        self.assertEqual(both, 1)

    def test_mixture_error_sharp(self):
        # The row attaining the fair bound fails both perturbed books.
        rows = t.best_rows(F(1, 2))
        u, v = rows[0][0], rows[1][0]
        p, q = F(1, 4), F(3, 4)
        for grey in (p, q):
            totals, _ = t.pooled(grey, *rows)
            self.assertEqual(abs(totals[0]-F(1, 3)), F(1, 18))
        self.assertEqual(abs((p-q)*(u-v)), 6*F(1, 18))


class Boards(TestCase):
    def test_equal_area(self):
        row, isolated = t.small_boards()
        self.assertEqual((len(row), len(isolated)), (12, 12))
        start, end = (0, F(3, 8)), (F(1, 2), F(3, 8))
        self.assertEqual(t.wet_fraction(4, row, start, end), 0)
        self.assertEqual(t.wet_fraction(4, isolated, start, end), 1)
        # Squared distances on the lifted grid, including translations of a cell.
        dry = set(product(range(4), repeat=2)) - isolated
        gaps = [sum(max(0, abs(x-y-4*k)-1)**2 for x, y, k in zip(a, b, shift))
                for a, b in product(dry, repeat=2)
                for shift in product((-1, 0, 1), repeat=2)
                if a != b or shift != (0, 0)]
        self.assertEqual(min(gaps), 1)
        self.assertLess(F(1, 4)**2, 2*F(1, 4)**2)
        self.assertLess(2*F(1, 4)**2, F(1, 2)**2)
        # Parametrize the diagonal by (s,s). Its dry part ends at s=1/4.
        self.assertEqual(t.wet_fraction(4, isolated, (0, 0), (F(1, 4),)*2), 0)
        self.assertEqual(t.wet_fraction(4, isolated, (F(1, 4),)*2, (F(1, 2),)*2), 1)

    def test_grid_lines(self):
        _, board = t.small_boards()
        for start, end in [((0, 0), (F(1, 2), 0)), ((0, 2), (0, -3))]:
            self.assertEqual(t.wet_fraction(4, board, start, end), 1)
            self.assertEqual(t.wet_fraction(4, board, start, end, lines=False), 0)
        a, b = (-1, F(1, 8)), (2, F(1, 8))
        for lines in (True, False):
            self.assertEqual(t.wet_fraction(4, board, a, b, lines), F(1, 2))
        with self.assertRaises(ValueError):
            t.wet_fraction(4, board, a, a)

    def test_phase_intersections(self):
        # Independent rational extrema, including odd grids and singleton arcs.
        for m in range(1, 5):
            n = m**3
            limits = []
            for i in range(n):
                a, b = F(i, n), F(i+1, n)
                ends = [min(x, 1-x)**2 for x in (a, b)]
                if a <= F(1, 2) <= b:
                    ends.append(F(1, 4))
                limits.append((min(ends), max(ends)))
            for p in (0, F(1, 7), F(1, 2), 1):
                wet = t.phase_board(m, p)
                for i, j in product(range(n), repeat=2):
                    lo, hi = (m*m*(a+b) for a, b in zip(limits[i], limits[j]))
                    self.assertEqual((i, j) in wet, ceil(lo-p) <= floor(hi))
