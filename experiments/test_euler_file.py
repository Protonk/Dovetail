"""Compare the finite local record with the same record plus a conductor."""
from contextlib import redirect_stdout
from io import StringIO
from math import prod
from pathlib import Path
from unittest import TestCase

import euler_file as ef
import euler_more as more
import last_prime as stein

NOTES = Path(__file__).resolve().parents[1] / "notes"


class EulerFile(TestCase):
    def test_conductor_is_input(self):
        ref = ef.reference()
        self.assertEqual(set(ref), ef.large_list())
        self.assertEqual([ref[p] for p in (2,3,5,11,13,17,117223)], [-1,-3,-4,-6,-6,-6,1])
        self.assertTrue(ef.matches(ef.N, dict(ref), ref))
        self.assertFalse(ef.matches(None, ref, ref))
        self.assertFalse(ef.matches(ef.N*7**2, ref, ref))
        short = dict(ref)
        del short[117223]
        self.assertFalse(ef.matches(ef.N, short, ref))
        self.assertFalse(ef.matches(ef.N, {**ref, 13: 6}, ref))

    def test_primes(self):
        with redirect_stdout(StringIO()) as buf:
            ef.run()
        self.assertEqual(buf.getvalue(), (NOTES/"euler-run.txt").read_text())
        self.assertEqual(ef.cutoff(), 14653)
        self.assertEqual(len(ef.large_list()), 1717)
        self.assertTrue(ef.no_line(3, 2) and ef.no_line(3, 5))
        self.assertTrue(ef.no_line(5, 3) and ef.no_line(5, 7))
        self.assertFalse(ef.no_line(3, 7))  # X^2+3X+3 splits mod 7

    def test_both_tens(self):
        with redirect_stdout(StringIO()) as buf:
            twists = more.run()
        self.assertEqual(buf.getvalue(), (NOTES/"euler-more-run.txt").read_text())
        self.assertEqual(len(twists), 40)
        # Local equality of the models even at 2 needs the division by 4.
        modulus = prod(ef.large_list())
        for d in twists.values():
            self.assertEqual((d-1) % (4*modulus), 0)
        with redirect_stdout(StringIO()):
            rows = stein.run()
        def at(t, i):
            return None if t is None else stein.reduce_point(*t)[i]
        allowed = []
        for q in ((7,7),(8,2)):
            allowed.append({p for p,r in twists if r == q and
                            (None,None,at(p,2),at(q,3)) in rows})
        self.assertEqual([len(s) for s in allowed], [10,10])
        self.assertFalse(allowed[0] & allowed[1])
        self.assertNotIn((5,10), allowed[0])
        self.assertIn((5,10), allowed[1])

    def test_add_queries(self):
        for places in (set(), {7}, {7,19,23,101}):
            _,_,_,d,row,_,_ = ef.twist(places)
            self.assertEqual((d-1) % (4*prod(ef.BASE | places)), 0)
            self.assertEqual(row, [None, None, (5,10), (7,7)])
        with self.assertRaises(ValueError):
            ef.twist(set(), ((0,0),(7,7)))
