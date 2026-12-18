"""Synthetic controls for Opus and Sol. No curve or mixed L-function asserted."""
from fractions import Fraction as F
from unittest import TestCase

from walk import date_pairs


class Passage(TestCase):
    def test_axes_with_saved_precision(self):
        # Coefficients indexed by (power of x, power of T). Fix both character
        # axes across alternatives, including the extra digit from level 343.
        for prime, h, first in [(5, {4: 1}, 4), (7, {4: 21, 5: 7, 6: 39}, 6)]:
            for eps, order in [(0, 4), (F(1, 10**9), 2)]:
                poly = {(0, j): c for j, c in h.items()}
                poly[4, 0] = 9
                poly[2, 0] = eps
                self.assertEqual({j: c for (i, j), c in poly.items() if i == 0}, h)
                self.assertEqual(min(j for j, c in h.items() if c % prime), first)
                self.assertEqual(min(i for (i, j), c in poly.items() if j == 0 and c), order)
                # The reported normalization is half the Taylor coefficient.
                for k, lo, hi in [(0, -1, 1), (2, -221871, 221871), (4, 4076838, 4888221)]:
                    self.assertTrue(lo <= 500000*poly.get((k, 0), 0) <= hi)

    def test_same_charles_different_bob(self):
        # Alice is already at four. Grant the cap and complex floor two at 1.
        report = [(4, None), (4, 4), (4, 4), (4, 4)]
        evidence = {1: (4, 2)}
        self.assertIsNone(list(date_pairs(report, evidence))[-1][-1])
        for wait in (0, 19):
            later = report + [(4, 4)]*wait + [(4, 2)]
            rows = list(date_pairs(later, evidence))
            self.assertIsNone(rows[-2][-1])
            self.assertEqual(rows[-1][-1], (4+wait, 4+wait))
            self.assertIsNone(list(date_pairs(later, {1: (4, None)}))[-1][-1])

    def test_certification_also_waits_for_the_entry(self):
        # Hypothetical independent floor four. First appearance and first
        # recognition can coincide, or differ even for the same proof date.
        for appearance, proof in [(1, 3), (3, 1), (2, 3)]:
            reports = [(4, None)]*appearance + [(4, 4)]*(4-appearance)
            rows = list(date_pairs(reports, {0: (4, None), proof: (None, 4)}))
            self.assertEqual(rows[-1][-1], (appearance, max(appearance, proof)))
