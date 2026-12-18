"""Release synthetic enclosures of the normalized second derivative."""
from fractions import Fraction as F
from unittest import TestCase

from walk import date_pairs


G = F(1, 10**6)  # hypothetical, never inferred from the saved interval
INITIAL = (-221871*G, 221871*G)


def replay(boxes, gap=None):
    """Alice is certified at four. Retain the intersection at each tick."""
    lo, hi = INITIAL
    pairs, proofs = [], {0: (4, 2)}
    for t, (left, right) in enumerate(boxes):
        lo, hi = max(lo, left), min(hi, right)
        if lo > hi:
            raise ValueError("empty intersection")
        has_zero = lo <= 0 <= hi
        if lo == hi == 0 or (gap is not None and -gap < lo and hi < gap):
            if not has_zero:
                raise ValueError("interval contradicts the gap")
            proofs[t] = (4, 4)
        pairs.append((4, 4 if has_zero else 2))
    return list(date_pairs(pairs, proofs))


class Recognition(TestCase):
    def test_identical_reports_and_intervals(self):
        boxes = [INITIAL, (-G, G), (-G/2, G/2), (-G/4, G/4)]
        plain, extra = replay(boxes), replay(boxes, G)
        self.assertEqual([r[1] for r in plain], [(4, 4)]*4)
        self.assertEqual([r[1] for r in extra], [r[1] for r in plain])
        self.assertEqual([r[-1] for r in plain], [None]*4)
        self.assertEqual([r[-1] for r in extra], [None, None, (0, 2), (0, 2)])

    def test_both_endpoints_and_arbitrary_wait(self):
        for day in (1, 2, 23):
            for hit in ((G, 2*G), (-2*G, -G)):
                boxes = [INITIAL]*day + [hit]
                for gap in (None, G):
                    rows = replay(boxes, gap)
                    self.assertEqual([r[1][1] for r in rows], [4]*day + [2])
                    self.assertIsNone(rows[-2][-1])
                    self.assertEqual(rows[-1][-1], (day, day))

    def test_copy_any_finite_precision(self):
        for n in (0, 1, 7, 100):
            boxes = [INITIAL] + [(-G/2**i, G/2**i) for i in range(1, n+1)]
            x = G/2**(n+1)
            self.assertTrue(all(lo < x < hi for lo, hi in boxes))
            # The even polynomial 9z^4 + 2xz^2 has u_2=x and u_4=9/2.
            self.assertTrue(4076838*G <= F(9, 2) <= 4888221*G)
            late = replay(boxes + [(x/2, x)])
            self.assertEqual(late[:-1], replay(boxes))
            self.assertEqual(late[-1][-1], (n+1, n+1))

    def test_limits_of_the_rules(self):
        with self.assertRaisesRegex(ValueError, "gap"):
            replay([INITIAL, (G/4, G/2)], G)
        # An exact singleton can give the answer with no gap premise.
        self.assertEqual(replay([INITIAL, (0, 0)])[-1][-1], (0, 1))
        # Two one-sided boxes can also certify through their intersection.
        self.assertEqual(replay([INITIAL, (0, G), (-G, 0)])[-1][-1], (0, 2))
