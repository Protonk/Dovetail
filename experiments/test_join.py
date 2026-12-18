"""The same surgery rule on two different equations. See notes/join.md."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import comb
from pathlib import Path
from unittest import TestCase

import contrast
import join
from astra import reflection
from charles import period
from companions import S


class Join(TestCase):
    def test_control_curve(self):
        with redirect_stdout(StringIO()) as out:
            central, second, row = join.run()
        record = Path(__file__).resolve().parents[1] / "notes/join-run.txt"
        self.assertEqual(out.getvalue(), record.read_text())
        self.assertTrue(central[0] < 0 < central[1])
        self.assertGreater(second[0], F(87, 100))
        self.assertEqual(row, (-4, -4, 8, -8, 8))
        self.assertEqual(sum(row), 0)
        self.assertEqual(reflection(join.N), reflection(234446))
        with self.assertRaisesRegex(ValueError, "unresolved"):
            join.isolate((F(-1, 10), F(1, 10)))

        # Predict the log-height quadrature from vertical symbols and a separate
        # calculation on the base path. Using eleven copies as on 389 fails.
        c = join.coefficients()
        lo, hi, _ = contrast.integrate(c, join.N, contrast.DIFFERENCE, order=0)
        l, h = period(join.CUBIC, (-1, 1, 15))
        self.assertTrue(lo <= 12*l <= 12*h <= hi)
        lo, hi, _ = contrast.integrate(c, join.N, contrast.TOTAL)
        self.assertTrue(80*second[0] < lo < hi < 80*second[1])
        self.assertGreater(lo, 44*second[1])
        with self.assertRaisesRegex(ValueError, "reflection"):
            contrast.integrate(c, join.N, (1, 0, 0, 0, 0))

    def test_weight_and_shift(self):
        # Sum over units gives the Ramanujan sum, including at zero.
        for n, (lo, hi) in enumerate(contrast.weights(contrast.TOTAL)):
            exact = (25*(n == 0)-5*(n % 5 == 0))*S
            self.assertTrue(lo <= exact <= hi)
        # Compare Fourier coefficients after shifts by log(5), including the
        # Jacobians 5 and 1/5. Index k corresponds to frequency k/5.
        c = join.coefficients()
        for k in range(1, len(c)//5):
            ramanujan = 25*(k % 5 == 0)-5
            mid = c[k//5] if k % 5 == 0 else 0
            right = 5*c[k//25] if k % 25 == 0 else 0
            left = F(c[k], 5)
            self.assertEqual(F(ramanujan*c[5*k], 25)-20*mid,
                             4*(left-2*mid+right))

    def test_boundary_and_interior(self):
        # Exact interior weights after moving the shifts onto u^k, in units log 5.
        for k, expected in ((2, [8, 0, 0]), (4, [8, 0, 48, 0, 0])):
            result = [4*(comb(k, j)*(1+(-1)**(k-j))-2*(j == k)) for j in range(k+1)]
            self.assertEqual(result, expected)
        # A compactly supported signed sequence. The two outer terms cancel
        # exactly in the unweighted sum. The fourth moment still sees the second.
        values = {-1: 1, 0: -2, 1: 1}
        def residual(i):
            return 4*(values.get(i-1, 0)-2*values.get(i, 0)+values.get(i+1, 0))
        self.assertNotEqual(sum(residual(i) for i in range(-1, 2)), 0)
        self.assertEqual([sum(i**k*residual(i) for i in range(-2, 3)) for k in (0, 2, 4)],
                         [0, 0, 96])
