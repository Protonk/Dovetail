from math import comb
from unittest import TestCase
from fourth_reading import corrected, fourth, moments, paths, slope, totals, weights


class FourthReading(TestCase):
    def test_lifts(self):
        for r in range(7):
            for t in range(7):
                self.assertEqual(comb(r+7*t, 4) % 49, (comb(r, 4)+7*t*slope(r)) % 49)
        same, fine = paths(weights())
        self.assertEqual(list(same.indices()), [(i, i) for i in range(8)])
        a, b = same.pair(7, 7)
        self.assertEqual(totals(a), (18, 18, 4, 18, 18, 4, 18))
        self.assertEqual(totals(b), totals(a))
        self.assertEqual(moments(a), (3, 4, 4, 2, 0, 5, 5))
        self.assertEqual((fourth(a), fourth(b)), (21, 14))
        self.assertEqual(list((same-fine).indices()), [(i, i) for i in range(1, 8)])
        for prefix in same.a:
            self.assertEqual(fourth(prefix), corrected(prefix))

    def test_totals_alone(self):
        # Synthetic redistribution within one block. No arithmetic claim.
        a = ((1, 0),)
        b = ((0, 1),)
        self.assertEqual(totals(a), totals(b))
        self.assertEqual((fourth(a), fourth(b)), (0, 35))
