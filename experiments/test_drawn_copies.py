"""Carry the two actual turns through the example with repeated copies."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import unittest

from angle_blocks import copies, dense, gap, matched, mixed


class Drawing(unittest.TestCase):
    def test_from_the_two_diagonals(self):
        lines = []
        for cosine in (F(1, 2), F(0)):
            def lengths(t):
                a, b = t
                return 16*a*a + 9*b*b + 24*cosine*a*b

            x, y = (1, 0), (0, 1)
            plus, minus = lengths((1, 1)), lengths((1, -1))
            q = plus + minus - 2*lengths(x)
            g, cross = gap(lengths, x, y), mixed(lengths, x, y)
            self.assertEqual((q, g, cross), (18, 0, (plus-minus)/2))
            lines.append(f"cos {cosine} plus {plus} minus {minus} Q {q} g {g} B {cross}")

            # Normalize the two axes before applying the unit-slot budget.
            for n in (1, 2, 3):
                for family in (dense, matched):
                    cost = family(cosine)
                    pair, combined, per_slot = copies(cost, n)
                    self.assertEqual(12*pair, cross)
                    self.assertEqual(combined, pair*(n*n if family is dense else n))
                    worst = max(F(cost(v), sum(a != 0 for a in v))
                                for v in product((-1, 0, 1), repeat=2*n) if any(v))
                    self.assertEqual(worst, per_slot)
                    self.assertEqual(worst > 3, family is dense and cosine == F(1, 2) and n == 3)
                    lines.append(f"{family.__name__} {n} {pair} {combined} {per_slot} max {worst}")

        archive = Path(__file__).resolve().parents[1] / "reports/opus-02/copies-first.txt"
        self.assertEqual(lines, archive.read_text().splitlines())


if __name__ == "__main__":
    unittest.main()
