from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from unittest import TestCase

from twist_index import P, check, cubic, numerator, ruler_only


class TwistIndex(TestCase):
    def test_residues_and_budget(self):
        with redirect_stdout(StringIO()):
            check()

    def test_primitive_input_without_ordinate(self):
        self.assertEqual(gcd(numerator(7592), cubic(7592)), 4*P)
        for lift in (-2, 0, 1):
            self.assertEqual(cubic(7592+lift*P) % (P*P), 43107*P)

    def test_same_ratio_without_two(self):
        def date(m):
            return 2*(m & -m)
        self.assertEqual({date(m) for _, m in ruler_only()}, {8})
        self.assertEqual([(m*m//(i*i), date(m)) for i, m in ((1, 4), (2, 8))],
                         [(16, 8), (16, 16)])

    def test_other_root_does_not_cancel(self):
        self.assertEqual(cubic(72734) % P, 0)
        self.assertEqual(numerator(72734) % P, 9272)
