from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from unittest import TestCase

import gram_height
import scale_points
import scale_rings
import split as s

ROOT = Path(__file__).resolve().parents[1]


class Selector(TestCase):
    def test_frozen_run(self):
        out = StringIO()
        with redirect_stdout(out):
            for n in (53771, 234446):
                s.run(n)
        self.assertEqual(out.getvalue(), (ROOT/"reports/split/first.txt").read_text())
        self.assertEqual(s.X[234446], tuple(F(k, scale_rings.UNIT) for k in scale_rings.new_interval()))
        lines = (ROOT/"notes/strip-run.txt").read_text().split("conductor 53771 ")[1]
        row, = (line for line in lines.splitlines() if line.startswith("x in units 1e-280"))
        a, b = (F(int(x), 10**280) for x in row.split()[-2:])
        self.assertLess(s.X[53771][0], a)
        self.assertLess(b, s.X[53771][1])

    def test_endpoints(self):
        for n, left, right in [(53771, F(28, 25), F(1279, 450)),
                               (234446, -F(65, 162), F(3, 25))]:
            pts = s.candidates(s.MODELS[n])
            p, l, r = s.choose(pts, *s.BOX[n])
            self.assertEqual((l, r), (left, right))
            self.assertEqual(s.choose(pts, r, r)[0], p)
            self.assertNotEqual(s.choose(pts, l, l)[0], p)
            with self.assertRaises(ValueError):
                s.choose(pts, l, r)
            with self.assertRaises(ValueError):
                s.choose(pts, r, r+F(1, 10**100))

    def test_same_answer_after_deletion(self):
        for n in s.MODELS:
            pts = s.candidates(s.MODELS[n])
            p = s.choose(pts, 0, 0)[0]
            q = s.choose(pts, *s.BOX[n])[0]
            self.assertEqual(p == q, n == 234446)
            pts.remove(p)
            other = s.choose(pts, *s.BOX[n])[0]
            self.assertEqual(other, s.choose(pts, 0, 0)[0])
            self.assertEqual(other[0]-p[0], F(6, 25))
            d = s.measure(s.MODELS[n], p, other)
            self.assertGreater(d.lo, 0)
            # Measure again on S,T directly, independent of the change-of-basis formula.
            a = s.chord(s.MODELS[n], p, other)
            b = s.chord(s.MODELS[n], p, (other[0], -other[0]-other[1]))
            e = s.measure(s.MODELS[n], a, b)
            self.assertLessEqual(e.lo, 4*d.hi)
            self.assertGreaterEqual(e.hi, 4*d.lo)
            self.assertGreater(e.lo, d.hi)
            self.assertLess(e.hi, 16*d.lo)

    def test_signed_price(self):
        for sign in (-1, 1):
            self.assertEqual(s.price(s.Interval(1, 1), sign, sign), "paid")
            self.assertEqual(s.price(s.Interval(0, 0), sign, sign), "dependent")
            self.assertEqual(s.price(s.Interval(1, 1), -1, 1), "unresolved")
        self.assertLess(max(map(abs, s.X[234446])), F(4, 10**271))
        self.assertGreater(gram_height.log_positive(5*10**270).lo / 2 - F(17, 6), 300)

    def test_old_model(self):
        model = s.MODELS[234446]
        self.assertEqual(s.duplication(model), (gram_height.NUM, gram_height.DEN,
                                               gram_height.R, gram_height.K))
        pts = s.candidates(model)
        self.assertEqual(pts, sorted(scale_points.points(100)))
        for x, _ in pts[:4]:
            self.assertEqual(s.height(model, x), gram_height.height(x, 6))
