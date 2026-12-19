"""A nonzero control, analytic budgets and the old quartic bound."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
import unittest

import strip as st


class Strip(unittest.TestCase):
    def test_both(self):
        with redirect_stdout(StringIO()) as out:
            st.run()
        self.assertEqual(out.getvalue(),(Path(__file__).resolve().parents[1]/"notes/strip-run.txt").read_text())
        records = [tuple(map(int,l.split()[-2:])) for l in out.getvalue().splitlines()
                   if l.startswith("x in units")]
        (a,b),(c,d) = records
        self.assertTrue(-151*10**10 < a < 0 < b < 151*10**10)
        self.assertTrue(29996*st.UNIT < c*10000 < d*10000 < 29997*st.UNIT)
        self.assertLess(b-a,4*10**12)

    def test_rouche(self):
        def dominates(r):
            return 2*F(151,10**270)*r**2+624*(2*r)**6/(1-2*r) < 8*r**4
        self.assertTrue(dominates(F(1,10**134)))
        self.assertFalse(dominates(F(1,10**135)))

    def test_guard(self):
        lo,hi = st.exp_box(0,0)
        self.assertTrue(lo<=st.S<=hi)
        self.assertEqual(st.multiply((-5,4),(st.S,2*st.S)),(-10,8))
        self.assertLess(sum(st.budgets()),F(151,10**270))
        with self.assertRaises(AssertionError):
            st.sample((st.S//79,st.S),[0,1])
