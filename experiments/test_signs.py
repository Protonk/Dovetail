"""Finite controls for simultaneous multiplicative signs."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from math import isqrt, prod
from pathlib import Path
from unittest import TestCase

import signs as s


class Signs(TestCase):
    def test_first_run(self):
        with redirect_stdout(StringIO()) as buf:
            s.run()
        record = Path(__file__).resolve().parents[1] / "notes/signs-run.txt"
        self.assertEqual(buf.getvalue(), record.read_text())
        chosen, log = s.choose(s.ROWS, 2)
        self.assertTrue(all(sign * c <= b for _, c, b, sign in log))
        self.assertTrue(any(p > 3 and 0 < c <= b and sign == 1
                            for p, c, b, sign in log))
        score = s.evaluate(s.ROWS, 2, chosen)[1]
        total = sum(b for _, _, b, _ in log)
        self.assertEqual(score, Fraction(7387, 576))
        self.assertTrue(183126 < 1000*total < 183127)
        self.assertGreater(s.evaluate(s.ROWS, 2, {p: 1 for p in chosen})[1], total)

    def test_charge_and_phase_before_grouping(self):
        # Re-factor whole products and use i^(a-b+c-d) directly.
        actual, counts = s.expand(s.test_row(8, 15, 1), 2)
        coefficients, tuples = Counter(), Counter()
        for a, b, c, d in product(range(8, 15), repeat=4):
            label = s.odd_factors(a*b*c*d)
            coefficients[label] += (1, 0, -1, 0)[(a-b+c-d) % 4]
            tuples[label] += 1
        self.assertEqual(counts, tuples)
        self.assertEqual(actual, coefficients)
        self.assertEqual(s.odd_factors(32), s.odd_factors(50))
        self.assertEqual(prod(s.odd_factors(32*50)), 1)

    def test_positive_decision_and_incompatible_zeros(self):
        # e(8) = e(2), e(9) = 1. Keeping + costs more than the constant term.
        a = s.test_row(8, 10, 0)
        b = s.test_row(8, 10, 2)
        chosen, log = s.choose([a], 1)
        self.assertEqual(chosen[2], 1)
        self.assertEqual(s.evaluate([a], 1, chosen)[1], 2)
        self.assertEqual(log[0][1], 1)
        for x in (-1, 1):
            both, score = s.evaluate([a, b], 1, {**chosen, 2: x})
            self.assertEqual(sorted(abs(r) for r, _ in both), [0, 2])
            self.assertEqual(score, 2)

    def test_finite_greedy_choices_need_not_persist(self):
        # Same two integers, extra tests already enough to reverse the sign.
        a = s.test_row(12, 14, 0)
        b = s.test_row(12, 14, 2)
        first, _ = s.choose([a], 1)
        later, log = s.choose([a, b, b], 1)
        self.assertEqual((first[13], later[13]), (-1, 1))
        _, c, budget, _ = log[-1]
        self.assertGreater(first[13]*c, budget)

    def test_three_frequencies_after_fixing_five(self):
        # 8, 9, 10 have free labels 2, 1, 2 after fixing e(5) = +1.
        # Evaluate at cube roots exactly, with |a+b*w|^2 = a^2-ab+b^2.
        labels = [prod(s.odd_factors(n) - {5}) for n in range(8, 11)]
        self.assertEqual(labels, [2, 1, 2])
        mass = sum(m*m for m in Counter(labels).values())
        for x in (-1, 1):
            norms = []
            for j in range(3):
                bins = [0, 0, 0]
                for label, sign in zip(labels, (x, 1, x)):
                    bins[j*label % 3] += sign
                a, b = bins[0]-bins[2], bins[1]-bins[2]
                norms.append(a*a-a*b+b*b)
            self.assertEqual(sum(norms), 3*mass)
            self.assertGreaterEqual(max(norms), mass)
            self.assertGreater(mass, len(labels))

    def test_prices_cannot_be_sign_moments(self):
        r2, r3, r6 = (Fraction(1, isqrt(n)) for n in (2, 3, 6))
        # (1-x)(1-y) is nonnegative for any real signs.
        self.assertLess(1-r2-r3+r6, 0)
