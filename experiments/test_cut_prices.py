from ast import literal_eval
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import comb
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree

import cut_drawer as drawer
import cut_prices as cuts
import cut_figures
import fold_steps

RECORDS = Path(__file__).resolve().parents[1]/'reports'/'cut-prices'


class CutPrices(TestCase):
    def test_first(self):
        for program, name in [(cuts.main, 'checked.txt'), (drawer.main, 'drawer.txt')]:
            out = StringIO()
            with redirect_stdout(out):
                program()
            self.assertEqual(out.getvalue(), (RECORDS/name).read_text())

    def test_first_comparison(self):
        first, checked = [(RECORDS/name).read_text().splitlines()
                          for name in ('first.txt', 'checked.txt')]
        self.assertEqual(first[:7], checked[:7])
        self.assertNotEqual(first[-1], checked[-1])
        # Only the K column of the grid numbers was revised.
        self.assertEqual([line.rsplit(' (', 1)[0] for line in first[9:]],
                         [line.rsplit(' (', 1)[0] for line in checked[9:]])

    def test_plots(self):
        for name, svg in [('cut-crest', cut_figures.jump), ('cut-charge', cut_figures.charges)]:
            s = svg()
            ElementTree.fromstring(s)
            target = RECORDS.parents[1]/'paper'/(name+'.svg')
            self.assertEqual(s, target.read_text())

    def test_search(self):
        out = StringIO()
        with redirect_stdout(out):
            for strict in (True, False):
                print(strict, drawer.search(20, strict))
        self.assertEqual(out.getvalue(), (RECORDS/'string-search.txt').read_text())
        out = StringIO()
        with redirect_stdout(out):
            found = drawer.second()
        record = (RECORDS/'string-second.txt').read_text().splitlines()
        self.assertEqual(out.getvalue().splitlines(), record[:2])
        for candidate in record[2:]:
            self.assertIn(literal_eval(candidate), found)
        self.assertIn(drawer.PUBLIC, {s for _, s, *_ in found})

    def test_bag(self):
        bills = [(r, cuts.peaks(p)) for r, p in cuts.wager() if not sum(p.values())]
        self.assertEqual(bills, [((58, 35, 25, 5), (2,)), ((58, 25, 5, 35), (1,))])
        self.assertEqual({abs(r[0]+r[1]-88) for r, _ in bills}, {5})
        self.assertEqual(cuts.peaks({1: -290, 2: 275, 3: -20, 4: 35}), (1,))
        self.assertEqual(F(290+275, 2)-275, F(15, 2))
        # A tie on a different row of four charges must retain both winners.
        self.assertEqual(cuts.peaks({1: -165, 2: 165, 3: -20, 4: 20}), (1, 2))

    def test_fold(self):
        for m in (*range(1, 12), 16, 32):
            rates, charges, multiplier = cuts.ledger(m)
            steps, ledger = fold_steps.ledger(2*m)
            sites = {1-2*F(i, m)**2: i for i in range(m)}
            sites[fold_steps.fold(1-F(1, 2*m))] = 'P'
            self.assertEqual({sites[s]: x for s, x in steps[1:]},
                             {j: multiplier*r for j, r in rates.items()})
            self.assertEqual({sites[s]: x for s, x in ledger},
                             {j: multiplier*r for j, r in charges.items()})
        for bad in [0, -1, F(1, 2)]:
            with self.assertRaises(ValueError):
                cuts.folded(bad)

    def test_comparison(self):
        for m in range(1, 100):
            rates, prices, _ = cuts.ledger(m)
            self.assertEqual(cuts.peaks(rates), (1,) if m == 2 else (0,))
            self.assertEqual(0 in cuts.peaks(prices), m <= 8)
            k = cuts.bound(m)
            for j in range(1, m):
                t = F((m-j)*comb(2*m, m+j), m*comb(2*m, m))
                self.assertLessEqual(abs((-1)**j*rates[j]-t), 2*k)
        # The displayed bound is sufficient. It does not locate the first split.
        for h in (1, 2, 3, 4):
            rates, prices, _ = cuts.ledger(64*h*h)
            self.assertGreaterEqual(rates[2*h], F(7, 8))
            self.assertGreater(abs(prices[2*h]), max(abs(prices[i]) for i in range(h+1)))

    def test_drawer(self):
        s = drawer.PUBLIC
        self.assertEqual(drawer.peaks(s), [4])
        self.assertEqual([drawer.peaks(drawer.terms(r, s)) for r in [drawer.A, drawer.B]],
                         [[7], [4]])
        self.assertEqual([sum(r[:3]) for r in [drawer.A, drawer.B]], [4, 8])
        self.assertEqual([max(r[:3]) > 3 for r in [drawer.A, drawer.B]], [False, True])
        for xs in product((-1, 0, 1), repeat=4):
            p = drawer.extend(*xs)
            drawer.require(p)
            self.assertEqual(33*p[4], -9*p[1]+5*p[3]+2*p[6]-8*p[7])
        self.assertEqual(F(abs(drawer.SHARP[4]), max(map(abs, drawer.SHARP))), F(8, 11))
        self.assertEqual(drawer.peaks(drawer.LINEAR), [5])
        self.assertEqual(drawer.moment(drawer.LINEAR), -97)
        with self.assertRaises(ValueError):
            drawer.rule(tuple(-u for u in s))
