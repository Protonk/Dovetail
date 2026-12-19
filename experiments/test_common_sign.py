"""Twisting both curves preserves their tensor products, with a ramified-prime trap."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import TestCase

import common_sign as cs
from companions import count
import four
import row
from reader import prime


def traces(p, d=1):
    return tuple(p+1-count((d*a, d*d*b, d**3*c), p)
                 for a, b, c in (four.C, row.CUBIC))


def products(v):
    a, b = v
    return a*a, a*b, b*b


class CommonSign(TestCase):
    def test_intervals(self):
        with redirect_stdout(StringIO()) as buf:
            bounds = cs.run()
        note = Path(__file__).resolve().parents[1] / "notes/common-sign-run.txt"
        self.assertEqual(buf.getvalue(), note.read_text())
        for lo, hi in bounds:
            self.assertGreater(lo, 0)
            self.assertLess(lo, hi)

    def test_twisted_cubics(self):
        for p in range(3, 400, 2):
            if not prime(p) or (four.N*row.N*cs.Q) % p == 0:
                continue
            x, y = traces(p), traces(p, cs.D)
            self.assertEqual(y, tuple(cs.character(p)*v for v in x))
            self.assertEqual(products(x), products(y))
        self.assertEqual(traces(3), (-3, 1))
        self.assertEqual(traces(3, cs.D), (3, -1))
        self.assertNotEqual(products((-3, 1)), products((3, 1)))
        self.assertEqual(traces(cs.Q), (-20, -7))
        self.assertEqual(cs.character(cs.Q), 0)
        self.assertNotEqual(products(traces(cs.Q)), products((0, 0)))
