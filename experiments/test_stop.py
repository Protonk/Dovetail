"""Exact controls and printed data for the introductory paper."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from unittest import TestCase

import dated389
import small
import stop
import stop_figure
from walk import date_pairs

ROOT = Path(__file__).resolve().parents[1]
PAPER = (ROOT/'paper/when-may-i-stop.md').read_text()


class Stopping(TestCase):
    def test_replay(self):
        buf = StringIO()
        with redirect_stdout(buf):
            stop.run()
        self.assertEqual(buf.getvalue(), (ROOT/'reports/stop/first.txt').read_text())
        self.assertEqual(stop_figure.draw(), (ROOT/'paper/stop-strip.svg').read_text())
        self.assertEqual(stop_figure.limits(), (ROOT/'paper/stop-limits.svg').read_text())

    def test_marks(self):
        rows = list(stop.circle(55, 16, 2))
        self.assertEqual({x: (l, r) for x, l, r, _ in rows if l != r},
                         {(53-16*k) % 55: (k+1, k+32) for k in range(24)})
        self.assertEqual(rows[30][:3], (15, 24, 55))
        self.assertEqual(rows[30][3][23::31], '=+')
        for n in range(1, 56):
            # Length is the number of open unit cells missed.
            lengths = [sum(row[col] > n for row in rows[1::2]) for col in (1, 2)]
            self.assertEqual(*lengths)
            if n == 30:
                self.assertEqual(lengths[0], 1)
            if n >= 31:
                self.assertEqual(lengths[0], 0)
                self.assertEqual(sum(row[2] > n for row in rows), 55-n)
        for x, _, right, _ in stop.circle(31, 9, 1):
            self.assertEqual(right is None, x.denominator == 1)

    def test_recovery(self):
        starts = (0, 1, 53, 54)
        self.assertEqual(len({x >= 53 for x in starts}), 2)
        self.assertEqual(len({(x >= 53, x % 2) for x in starts}), 4)
        self.assertEqual(sum((53 if x >= 53 else 0) == x for x in starts), 2)
        self.assertEqual(len({d <= 31 for d in (24, 55)}), 2)
        self.assertEqual(len({d <= 55 for d in (24, 55)}), 1)

    def test_dates_and_accuracy(self):
        rows = list(stop.intervals(stop.estimates()))
        for n, x, r, l, u, choice, error in rows[:4]:
            self.assertIn(f'| {n} | ${x}$ | ${r}$ | $[{l},{u}]$ | {choice} |', PAPER)
        self.assertEqual([row[5] for row in rows], [0, 1, 1, 1, 1, 1])
        self.assertEqual(next(n for n, _, _, l, *_ in rows if l > 0), 2)
        self.assertEqual(next(n for n, _, r, l, *_ in rows if l > r/2), 3)
        self.assertEqual(next(row[0] for row in rows if row[-1] <= F(1, 32)), 5)
        rival = stop.estimates()[:3]+(F(-1, 16), F(1, 16))
        self.assertEqual([row[5] for row in stop.intervals(rival)], [0, 1, 1, 0, 1])
        for n, x in enumerate(rival):
            self.assertLessEqual(abs(x-F(1, 16)), F(1, 2**n))
        # At the positive threshold the next report can be a tie.
        self.assertEqual(list(stop.intervals([F(3, 2), F(0)]))[-1][5], 0)
        with self.assertRaises(ValueError):
            list(stop.intervals([F(0), F(2)]))

    def test_two_clocks(self):
        rows = [(2, 6)] + [(4, 4)]*4
        out = list(date_pairs(rows, {3: (4, None), 4: (None, 4)}))
        self.assertEqual([dates for *_, dates in out], [None]*4+[(1, 4)])
        later = list(date_pairs(rows[:-1]+[(4, 2)], {3: (4, None)}))
        self.assertIsNone(later[-1][-1])

    def test_delayed_enclosure(self):
        # Equality supplies a gap cap of zero from stage 0. Keep descent at 3.
        for first, known in ((1, 1), (6, 3)):
            pairs = [(2, None)]*first + [(2, 2)]*(7-first)
            out = list(date_pairs(pairs, {3: (2, None)}, gap_bounds={0: 0}))
            self.assertEqual(out[-1][-1], (first, first))
            self.assertTrue(all(row[-1] is None for row in out[:first]))
            self.assertEqual(next(t for t, _, bounds, _ in out if bounds == (2, 2)), known)
            if first == 6:
                self.assertEqual(out[3][1:], ((2, None), (2, 2), None))

    def test_printed_curve(self):
        for p, finite in [(3, {(0, 0), (0, 2)}), (11, {(3, 5), (6, 4), (6, 6)})]:
            twice = {small.double(1, -2, p, x, y) for x, y in small.points(1, -2, p)}
            self.assertEqual(twice, finite | {None})
            self.assertIn('O,'+','.join(f'({x},{y})' for x,y in sorted(finite)), PAPER)
        w, c = small.coefficients(389, 1, -2, 48)
        self.assertEqual(w, 1)
        x, y = 299, 194
        self.assertEqual((y*y+y-small.rhs(1, -2, x)) % 389, 0)
        self.assertEqual(((2*y+1) % 389, (3*x*x+2*x-2) % 389), (0, 0))
        self.assertEqual((3*x+1) % 389, 148**2 % 389)
        self.assertIn(','.join(map(str, c[1:9])), PAPER)
        self.assertEqual(len(list(small.points(1, -2, 389)))+1, 389)
        for j in (0, 2):
            with redirect_stdout(StringIO()):
                lo, hi = dated389.interval(c, j)
            self.assertIn(fr'{lo/1e6:.6f}\le u_{j}\le{hi/1e6:.6f}', PAPER)
        with redirect_stdout(StringIO()):
            rec = list(dated389.release())
        for low in [True, False]:
            results = dated389.compare(rec, low_order=low)
            self.assertEqual(results[-1][-1], (1, 3 if low else 4))
            self.assertIsNone(dated389.compare(rec, low_order=low, omit_cap=True)[-1][-1])
