"""Separate the original ticket, the law of a fresh ticket and evidence of erasure."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from pathlib import Path
from unittest import TestCase

import again as a
from again_figures import FIGURES
from zero_seven import passes


class Again(TestCase):
    def test_single_pass_evidence(self):
        self.assertEqual([''.join(map(str, b)) for b in a.working_bits(a.columns())],
                         ["0111110000", "1000001111"])
        self.assertEqual(a.working_bits(iter(c) for c in a.columns()),
                         a.working_bits(tuple(a.columns())))
        self.assertEqual(a.black_dates(iter(a.AUDIT)), [41])
        self.assertEqual(a.black_dates(iter(())), [39, 40, 41, 42, 43])

    def test_figures(self):
        paper = Path(__file__).resolve().parents[1]/'paper'
        for name, draw in FIGURES.items():
            self.assertEqual((paper/f'again-{name}.svg').read_text(), draw())

    def test_first(self):
        with redirect_stdout(StringIO()) as out:
            a.run()
        path = Path(__file__).resolve().parents[1]/"reports/again/first.txt"
        self.assertEqual(out.getvalue(), path.read_text())

    def test_two_walks(self):
        cols = tuple(a.columns())
        bit = tuple(int(1 <= k <= 5) for k in range(10))
        self.assertEqual(a.working_bits(cols), [bit, tuple(1-b for b in bit)])
        self.assertEqual(cols[1][3], cols[1][8])
        for b, col in enumerate(cols):
            for i, j in product(range(10), repeat=2):
                self.assertEqual(col[i] == col[j], i == j or (i+j-b) % 10 == 0)
            scores = [a.scores(row, 10) for row in a.days(col, bit)]
            self.assertEqual([f for f, p in scores],
                             [tuple(range(10))]*2+[(0, 5) if b == 0 else (), ()])
            self.assertEqual([10*p for f, p in scores], [10, 10, 6-b, 1])
            for records in a.days(col, bit):
                forced, p = a.scores(records, 10)
                q = sum(F(1, len(g)) for g in a.fibres(records))/10
                self.assertEqual(20*q-12*p+1, 9*F(len(forced), 10))
        # A parity drawer of size five breaks the two-visit inference.
        self.assertEqual(20*F(1, 25)-12*F(1, 5)+1, -F(3, 5))

    def test_impulses(self):
        self.assertEqual(tuple(w for _, w in a.A), (6, -24, 36, -24, 6))
        self.assertEqual(tuple(w for _, w in a.B), (119, -416, 546, -320, 71))
        for u, v in a.FILES:
            for x in (-1, 0, F(5, 6), 1):
                self.assertEqual(a.gap((u, v), 3, x), 12*v)
                self.assertEqual(a.gap((u, v), 5, x), 6*u+6*v*(x*x-1))
            for x in (-1, 1):
                self.assertEqual(a.pair(a.signal(u, v), 5, x), (0, -6*u))
        old = [a.gap(file, 3, 0) for file in a.FILES]
        fresh = [2*a.gap(file, 5, 1) for file in a.FILES]
        self.assertEqual(Counter(old), Counter(fresh))
        self.assertEqual(sum(x == y for x, y in zip(old, fresh)), 2)

    def test_seven_slips(self):
        _, answers, rows, _ = a.experiment()
        self.assertEqual((len(rows), len(answers), len(a.TAILS)), (98, 128, 32))
        for keep, answer in answers.items():
            self.assertEqual(answer, tuple(v for i, v in enumerate(answers[()])
                                           if all(passes(row, i, keep) for row in rows)))
        trials = Counter()
        for t in a.TAILS:
            diary = a.diary(t)
            self.assertEqual(a.last_day(diary), min(t+(44,))-1)
            for before, after in zip(diary, diary[1:]):
                self.assertTrue(all(before[i] != before[j] or after[i] == after[j]
                                    for i, j in product(range(3), repeat=2)))
            for states in diary:
                groups = a.fibres(states)
                best = max(sum(i in g for i, g in zip(guesses, groups))
                           for guesses in product(range(3), repeat=len(groups)))
                _, probability = a.scores(states, 6)
                self.assertEqual(3*probability, best)
                trials[len(groups), 18*probability] += 1
        self.assertEqual(trials, {(1, 6): 128, (2, 12): 2, (3, 18): 62})
        self.assertEqual(a.scores(a.diary(())[-1], 6)[0], (2,))
        self.assertEqual(a.scores(a.diary((44,))[-1], 6)[0], (0,))

    def test_dates(self):
        records = [a.diary(t) for t in a.TAILS]
        self.assertEqual(len({tuple(row[2] for row in d) for d in records}), 1)
        self.assertEqual(Counter(map(a.last_day, records)), {39: 16, 40: 8, 41: 4, 42: 2, 43: 2})
        self.assertEqual([a.black_dates(a.AUDIT[:i]) for i in range(4)],
                         [[39, 40, 41, 42, 43], [39, 40, 41], [40, 41], [41]])
        for subset in a.choices(a.AUDIT):
            self.assertEqual(a.black_dates(subset) == [41], len(subset) == 3)
        d = a.diary((42,))
        self.assertEqual(a.last_day(d+(d[-1],)), 41)
        self.assertEqual(a.last_day(d+(d[0],)), 45)

    def test_blind_and_informed(self):
        blind, pooled, separate = a.best_tables()
        self.assertEqual(blind, [(12, ((2, 2, 2), (2, 2, 2)))])
        self.assertEqual(len(pooled), 19)
        hits, winner = max(pooled)
        self.assertEqual(hits, 20)
        self.assertEqual(dict(a.tables())[winner], (((8, 6, 4), 10), ((4, 6, 8), 10)))
        self.assertEqual([(len(s), max(s)) for s in separate], [(10, 12), (10, 12)])

    def test_strip_cost(self):
        for j, q in zip(a.STOPS, a.STRIPS):
            self.assertTrue(0 < q <= 16**3)
            self.assertEqual(q % 2, 0)
            self.assertEqual(F(q, 512), F(8*q, 16**3))
            self.assertTrue(0 < F(q, 512) < 1)
            for L in (729, 904):
                self.assertEqual(q*q*L < 81*256**2, j >= 1)
                self.assertNotEqual(q*q*L, 81*256**2)
        for station, col in zip((88, 82), a.columns()):
            self.assertEqual(a.fibres(a.distances(station)), a.fibres(col))
        self.assertEqual(a.distances(82)[:2], (6, 6))

    def test_loss_and_recovery(self):
        self.assertEqual(a.midpoint(4, 1)[1], F(2, 25))
        self.assertEqual(a.midpoint(5, 1), (F(13, 4), F(-1, 156)))
        self.assertEqual(a.midpoint(6, 1)[0], F(177, 49))
        self.assertLess(a.interior(6, True)[1], F(39, 49))
        self.assertLess(F(39, 49), a.interior(6)[1])
        for n, u in product((*range(1, 10), 100, 10**30), (1, 2)):
            centres, radius = a.interior(n)
            middle, margin = a.midpoint(n, u)
            width = 1-F(n, n+1)**2
            self.assertEqual(middle, 6*u-9*width)
            self.assertEqual(margin, F(3*(-2*n*n+9*n+4), (n+8)*(n+1)**2))
            self.assertEqual(margin > 0, n <= 4)
            for v in (1, 2):
                self.assertEqual(abs(centres[u, v]-middle) <= radius, n >= 5)
            for station in (88, 82):
                rivals = a.collisions(station, u, n)
                self.assertEqual(len(rivals), 0 if n <= 4 else (4 if station == 88 else 5))
                if n >= 5:
                    self.assertEqual((0, 1) in rivals, station == 82)
                    # With day four kept, no pair can give the same two reports.
                    self.assertFalse(set(rivals).intersection(a.collisions(station, u, 4)))
                if n >= 6:
                    self.assertEqual(a.interior(n, True), (centres, width))
                    self.assertFalse(a.collisions(station, u, n, permit=True))
