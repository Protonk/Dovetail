"""Keep recognition, truth and the equality verdict separate."""
from contextlib import redirect_stdout
from io import StringIO
from unittest import TestCase

from dated389 import compare, period_floor, release
from small import point_witnesses, rank_cap
from walk import continuations, date_pairs, dates, reports, run


class Finality(TestCase):
    def test_dated_values_survive_reuse(self):
        def reuse(start, later):
            buf = list(start)
            yield buf
            buf[:] = later
            yield buf
            yield buf

        rows = [(2, 6), (4, 4), (4, 4)]
        for seq in (rows, reuse(*rows[:2]), [*rows[:2], [4, 4]]):
            replay = list(date_pairs(seq, {2: (4, 4)}))
            self.assertEqual([r[1] for r in replay], rows)
            self.assertEqual(replay[-1][-1], (1, 2))
        self.assertEqual(list(date_pairs([(4, 4), [4, 4]], {0: (4, 4)}))[-1][-1], (0, 0))
        with self.assertRaisesRegex(ValueError, "lost evidence"):
            list(date_pairs(reuse((1, 3), (0, 4)), {}))

    def test_unequal_final(self):
        _, history, extra = next(row for row in continuations() if row[0] == "unequal and final")
        self.assertEqual(run(history, 5, True)[2:4], (1, None))
        self.assertEqual(run(history, 5, False)[2:4], (1, 3))
        rows = list(dates(reports(history), extra))
        self.assertEqual(rows[3][1], (4, 2))
        self.assertEqual([r[-1] for r in rows], [None]*4 + [(3, 4)])

    def test_sign_matters(self):
        history = [(0, 1), (1, 1), (2, 1)]
        # The absolute gap is already its final value at date zero.
        self.assertEqual([abs(a-b) for a, b in history], [1, 0, 1])
        rows = list(date_pairs(history, {}, gap_bounds={0: 1}))
        self.assertEqual([r[-1] for r in rows], [None, None, (2, 2)])
        negative = [(0, None), (0, 1), (0, 1)]
        rows = list(date_pairs(negative, {}, gap_bounds={2: -1}))
        self.assertEqual(rows[-1][-1], (1, 2))
        self.assertEqual(rows[-1][2], (0, 1))

    def test_one_short(self):
        # A bound of 1 alone leaves rank five available. The order has two candidates.
        rows = list(date_pairs([(4, 4)]*2, {}, gap_bounds={0: 1, 1: 0}))
        self.assertEqual(rows[0][2:], ((5, 3), None))
        self.assertEqual(rows[1][-1], (0, 1))
        self.assertEqual(list(date_pairs([(4, 4), (5, 4)], {}, gap_bounds={0: 1}))[-1][-1],
                         (1, 1))
        with self.assertRaisesRegex(ValueError, "date 1"):
            list(date_pairs([(4, 4), (4, 2)], {}, gap_bounds={0: 1}))

    def test_cannot_take_back_evidence(self):
        for pair in [(0, 2), (1, 3), (1, None)]:
            with self.assertRaisesRegex(ValueError, "lost"):
                list(date_pairs([(1, 2), pair], {}))
        with self.assertRaises(ValueError):
            list(date_pairs([(0, 0)], {}, gap_bounds={0: 0.5}))
        with self.assertRaises(ValueError):
            list(date_pairs([(-1, 0)], {}))


class DatedCurve(TestCase):
    @classmethod
    def setUpClass(cls):
        with redirect_stdout(StringIO()):
            cls.record = list(release())

    def test_two_routes(self):
        for low, tick in [(False, 4), (True, 3)]:
            rows = compare(self.record, low_order=low)
            self.assertEqual([r[1] for r in rows], [(2, None)] + [(2, 2)]*4)
            self.assertEqual([r[-1] for r in rows], [None]*tick + [(1, tick)]*(5-tick))
            for n in range(1, 5):
                self.assertEqual(compare(self.record[:n], low_order=low), rows[:n])
            without = compare(self.record, low_order=low, omit_cap=True)
            self.assertEqual([r[1] for r in without], [r[1] for r in rows])
            self.assertTrue(all(r[-1] is None for r in without))

    def test_period_needs_sign_and_narrow_interval(self):
        for sign, interval in [(-1, (-4, 5)), (1, (-4, 3500)), (1, (1, 5))]:
            with self.assertRaises(ValueError):
                period_floor(sign, interval)

    def test_cases_have_limits(self):
        with self.assertRaises(ValueError):
            point_witnesses(389, 1, -2, [(0, 0)]*3)
        with self.assertRaises(ValueError):
            rank_cap(389, 1, 2)
