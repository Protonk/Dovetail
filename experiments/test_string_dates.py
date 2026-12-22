"""Exercise requests, loss of the promised scale and later changes."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from pathlib import Path
from unittest import TestCase

from string_dates import pulse, record, report, visit, walk


class Dates(TestCase):
    def test_saved_word(self):
        out = StringIO()
        with redirect_stdout(out):
            report("10110100010")
        path = Path(__file__).resolve().parents[1]/"reports/lantern/second.txt"
        self.assertEqual(out.getvalue(), path.read_text())

    def test_all_short_words(self):
        for bits in product([True,False],repeat=6):
            rows = list(walk(bits))
            self.assertEqual(record(rows), "".join(str(int(b)) for b in bits))
            # A fixed nine cannot recover even one letter in this family.
            self.assertTrue(all(mesh.rolled(9) == "yes" for _,mesh,_ in rows))
            for j,mesh,string in rows:
                self.assertEqual(string, 8+F(1,16**j))
                self.assertTrue(mesh.certificate(F(1,16**j)))
                self.assertEqual(mesh.n,3*4**j)

    def test_large_exact_visit(self):
        for b in (False,True):
            a,s = visit(100,b)
            self.assertEqual(a.rolled(s),"yes" if b else "no")
            self.assertGreater(s,8)
            self.assertEqual(float(s),8.0)
            self.assertEqual(a.rolled(8),"no")

    def test_one_later_agreement(self):
        never = list(pulse(lambda k: False,15))
        later = list(pulse(lambda k: k == 11,15))
        self.assertEqual(never[:12],later[:12])
        self.assertNotEqual(never[12],later[12])
        self.assertEqual(never[13:],later[13:])
        self.assertEqual(record(never).rfind("1")+1,1)
        self.assertEqual(record(later).rfind("1")+1,13)
        for k in range(21):
            history = pulse(lambda i: i == k,23)
            self.assertEqual(record(history).rfind("1")+1,k+2)
        # Dropping uniqueness invalidates a stop at the first later agreement.
        self.assertEqual(record(pulse(lambda k: k in (0,3),6)),"110010")
