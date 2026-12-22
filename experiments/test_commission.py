"""What the reader can bring back, and which instrument it was using."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations, permutations, product
from pathlib import Path
from unittest import TestCase

import commission as c
import run_distances as marks
import run_share

HERE = Path(__file__).resolve().parents[1]/'reports/commission'


class Commission(TestCase):
    def test_replays(self):
        for report, name in ((c.report, 'first'), (run_share.report, 'ratio'),
                             (marks.report, 'turnpike'), (marks.first_step, 'first-step'),
                             (marks.factors, 'factors')):
            with self.subTest(name=name):
                out = StringIO()
                with redirect_stdout(out):
                    report()
                self.assertEqual(out.getvalue(), (HERE/(name+'.txt')).read_text())

    def test_window(self):
        pairs = [(F(1, 2), 1, F(1, 2), 0)]*2 + [(F(2, 3), 1, F(1, 3), 0),
                (F(15, 16), F(255, 256), F(15, 256), F(15, 4096))]
        self.assertEqual([c.prices(s, a, b) for _, s, a, b in c.desks()], pairs)
        for budget, expected in [(F(239, 256), False), (F(15, 16), True),
                                 (F(254, 256), True), (F(255, 256), False), (1, False)]:
            self.assertEqual(all(max(x, z, t) <= budget < y for x,y,z,t in pairs), expected)

    def test_delivery(self):
        for name, slips, a, b in c.desks():
            first = c.best(slips)
            after = c.best(c.left(slips, [a]))
            self.assertEqual((first.low, first.high), (after.low, after.high))
            self.assertGreater(after.cost, first.cost)
            self.assertNotIn(first.witness, c.left(slips, [a]))
            cost, order, path = c.schedule(slips, [a,b])
            self.assertEqual(order, (b,a))
            self.assertEqual(cost, first.cost)
            self.assertEqual(path[0], first)
            for i, r in enumerate(path):
                self.assertIn(r.witness, c.left(slips, order[:i]))
            if name == 'order':
                # Raising the price by changing the unit after B spoils the comparison.
                self.assertEqual(path[1].cost, path[1].high-path[1].low)
                self.assertLess(path[1].cost, first.cost)

    def test_no_truncation(self):
        for n in range(3, 8):
            x, y, z, t = c.prices(c.cuttings(n), 'same', 'one')
            self.assertEqual((x,y,z,t), (F(15,16), F(255,256), F(15,256), F(15,4096)))
            self.assertLess(t, F(1, 256))
        with self.assertRaises(ValueError):
            c.cuttings(2)
        # If all three letters are tied we cannot pay the independent first price.
        tied = [s for s in c.cuttings() if s.name[2:5] in ('000','111')]
        self.assertEqual(c.best(tied).cost*256, F(4095,4096))

    def test_four_files(self):
        slips = c.orders(())
        self.assertEqual(len(slips), 11)
        self.assertEqual(sum(s.reading == 676 for s in slips), 2)
        self.assertEqual(sum(s.reading == 676 for s in c.left(slips, ['7'])), 1)
        def prices(p):
            return [c.best(c.left(slips, p[:i])).cost for i in range(5)]
        tally = Counter(max(prices(p)) for p in permutations('2357'))
        self.assertEqual(tally, {468:8, 500:6, 644:2, 660:8})
        v, p, path = c.schedule(slips, '2357')
        self.assertEqual(v, min(tally))
        self.assertEqual(prices(p), [x.cost for x in path])
        self.assertEqual(prices('5723'), [468,468,420,128,0])
        self.assertEqual(prices('5327'), [468,468,644,660,0])

    def test_file_controls(self):
        with self.assertRaises(ValueError):
            c.best([])
        with self.assertRaises(ValueError):
            c.schedule(c.orders(), '33')
        with self.assertRaises(ValueError):
            c.schedule(c.orders()[1:], '35')
        with self.assertRaises(ValueError):
            c.prices(c.orders()[:1], '3', '5')
        v, order, path = c.schedule(c.orders(), ())
        self.assertEqual((v, order, len(path)), (256, (), 1))

    def test_multiplier(self):
        for ds, expected in [([4], F(15,16)), ([4,4], F(255,256)), ([4]*3, F(4095,4096)),
                             ([12], F(143,144)), ([4,12], F(2303,2304))]:
            for word in product((0,1), repeat=len(ds)):
                self.assertEqual(1-list(run_share.timetable(ds, word))[-1][1], expected)
        for ds, word in [([2], [0]), ([0], [1]), ([-4], [1]), ([4], []), ([4],[2])]:
            with self.assertRaises(ValueError):
                list(run_share.timetable(ds, word))

    def test_pair_names(self):
        for factors in product([2, 3, 16], repeat=4):
            u = [F(1)]
            for n in factors:
                u.append(u[-1]/n)
            values = sorted(u[i]-u[j] for i,j in combinations(range(5), 2))
            for x in values:
                i,j = marks.identify(x, u)
                self.assertEqual(u[i]-u[j], x)
            self.assertGreaterEqual(min(y-x for x,y in zip(values, values[1:])), u[-1])
        self.assertEqual(marks.amounts((0,1,2), [4,2,1]), (1,2,3))
        self.assertEqual(abs(F(3,2)-1), abs(F(3,2)-2))
        for u in [[2,1,0], [3,2,1]]:
            self.assertEqual(marks.amounts((0,1,2), u), (1,1,2))
            with self.assertRaises(ValueError):
                marks.identify(1, u)
        # Dominance suffices for names but is not necessary. Cuts 4,3,2.
        self.assertEqual(len(set(marks.amounts(range(4), [10,6,3,1]))), 6)
        with self.assertRaises(ValueError):
            marks.identify(F(5,2), [4,2,1])

    def test_hint(self):
        a,b = marks.ENVELOPES
        live = marks.reconstruct(marks.distances(a))
        self.assertEqual(len(live), 4)
        self.assertEqual([z for z in live if marks.sorted_runs(z) == marks.sorted_runs(a)], [a,b])
        self.assertEqual([marks.runs(z)[:2] for z in (a,b)], [(1,2), (1,2)])
        self.assertEqual([4 in z for z in (a,b)], [True,False])
        self.assertEqual([marks.charge(z) for z in (a,b)], [10,9])
        self.assertEqual(marks.reconstruct([1,1,3]), [])
        self.assertEqual(marks.reconstruct([1,1,2]), [(0,1,2)])
        self.assertEqual(marks.reconstruct([1,2]), [])

    def test_rivals(self):
        self.assertEqual(marks.rivals(12, 9, False), marks.UNSORTED)
        self.assertEqual(marks.rivals(17, 9, True), marks.ENVELOPES)
        self.assertIsNone(marks.rivals(12, 9, True))

    def test_factor_reversal(self):
        self.assertEqual(marks.family(1, 2), marks.ENVELOPES)
        p,q = marks.family(1, 1)
        self.assertNotEqual(marks.sorted_runs(p), marks.sorted_runs(q))
        p,q = marks.family(1000, 2000)
        self.assertEqual(marks.charge(p)-marks.charge(q), 1000)
        with self.assertRaises(ValueError):
            marks.family(0, 1)

    def test_public_step(self):
        for z in marks.ENVELOPES:
            for label, ds in [('first',[12]+[4]*16), ('last',[4]*16+[12])]:
                word = tuple(int(sum(m<i for m in z)%2) for i in range(1,18))
                u = [F(1)] + [w for _, w in run_share.timetable(ds, word)]
                shares = marks.amounts(z,u,True)
                expected = z if label == 'first' else tuple(17-i for i in z[::-1])
                self.assertEqual(marks.read_from_zero(shares), expected)
                with self.assertRaises(ValueError):
                    marks.read_from_zero(shares[1:])
        for bad in [[], [F(0)], [F(2,3)], [F(1,3)], [F(17,18)], [F(143,144)]*2]:
            with self.assertRaises(ValueError):
                marks.read_from_zero(bad)
