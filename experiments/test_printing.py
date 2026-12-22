"""Exact controls for one review of all three files and for restricted moves."""
from fractions import Fraction as F
from itertools import combinations, product
import unittest

from printing import (BITS, BEATS, MOVES, collision_count, overlap, pairs, palette,
                      partitions, print_review, second_reader)
from reprint import books
from review_slope import signed_change, slope_signal
from seven_review import history


class Printing(unittest.TestCase):
    def test_cards(self):
        messages, first = pairs()
        self.assertEqual(messages, set(product(BITS, BEATS, BITS)))
        self.assertEqual(len(first), 392)
        for choices in first.values():
            self.assertEqual(len(choices), 8)   # All pairs, only half the triples
            self.assertEqual({(e, k) for e, k, h in choices}, set(product(BITS, MOVES)))
            self.assertEqual({(e, h) for e, k, h in choices}, set(product(BITS, BITS)))
            self.assertEqual({(k, h) for e, k, h in choices}, set(product(MOVES, BITS)))

    def test_actual_records(self):
        for w, e, k, h in product(range(16), BITS, MOVES, BITS):
            (s, r), next_book = books(w, "RT"[e]+"T")
            _, ((x, y), next_round) = history(-7, 0, 4, (k, 1))
            d = F(-4, 5)
            signal = slope_signal(0, d, F(3, 7)*h)
            self.assertEqual(signed_change(signal, 0), d)
            self.assertEqual(signed_change(signal, 1) != d, bool(h))
            review = print_review(s, r, x, y, e, k, h)
            self.assertEqual(second_reader(review, next_book, next_round), (1, 1, h))
        # Parity before reduction would be wrong at this join.
        self.assertNotEqual((-1) % 2, (-1) % 7 % 2)
        self.assertEqual(print_review(0, 0, 0, 0, 0, -1, 0), (0, 0, 0))

    def test_lower_bound(self):
        self.assertEqual(collision_count(), 28*27//2)
        # The witnesses are pairwise. A single target cannot serve all seven.
        self.assertFalse(set.intersection(*({(y+j)%7 for j in MOVES} for y in BEATS)))

    def test_full_contract(self):
        # Under the full promise one may choose the zero and curved sheets
        # AFTER aligning the two discrete openings.
        for x, v in product(BEATS, repeat=2):
            k, l = overlap(x, v)
            self.assertEqual((x+k)%7, (v+l)%7)
        for d, other, c in product((0, F(2, 3)), (1, F(-1, 3)), (-2, F(5, 7))):
            t = F(d-other)/c
            self.assertNotEqual(t, 0)
            self.assertEqual(signed_change(slope_signal(0, d, 0), t),
                             signed_change(slope_signal(0, other, c), t))

    def test_withdrawals(self):
        self.assertEqual(len(set(partitions(7))), 877)
        for menu in combinations(MOVES, 3):
            names = palette(menu)
            self.assertEqual(len(set(names)), 7 if -2 in menu and 1 in menu else 4)
            answers = {}
            for y, j in product(BEATS, menu):
                record = names[y], (y+j)%7
                self.assertEqual(answers.setdefault(record, j), j)
        self.assertIsNone(overlap(0, 3, (-2, -1, 0)))
        self.assertIsNotNone(overlap(0, 3, (-2, -1, 1)))
