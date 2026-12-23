from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations_with_replacement
from pathlib import Path
from unittest import TestCase

import chebyshev as c
import point_value as p
import fold_steps as f


class Steps(TestCase):
    def test_saved(self):
        root = Path(__file__).resolve().parents[1]
        for name, module in [('chebyshev', c), ('point', p), ('fold', f)]:
            out = StringIO()
            with redirect_stdout(out):
                module.main()
            self.assertEqual(out.getvalue(), (root/f'reports/turnpike/{name}.txt').read_text())

    def test_second_chebyshev_polynomial(self):
        for n in (8, 16, 32, 64):
            cuts, ledger = f.ledger(n)
            self.assertEqual(max(cuts, key=lambda a: abs(a[1])), (1, -p.centre(n)))
            site, value = max(ledger, key=lambda a: abs(a[1]))
            self.assertEqual(site, 1 if n <= 16 else F(127, 128))
            self.assertLess(abs(value), p.centre(n))
            self.assertEqual(sum(y for _, y in ledger), c.error(n, 1-F(1, n)))
        x = F(3, 4)
        self.assertEqual(f.folded_row(8, x), f.folded_row(8, -x))
        # An odd addition has no consistent value at a folded pair.
        for probe in (x, -x):
            row = c.weights(8, probe)
            self.assertEqual(sum(t*w for t, w in row), probe)
            self.assertEqual(f.rising(f.fold(probe)), c.runge(probe))

    def test_peak(self):
        a, b = c.pi_bounds()
        self.assertTrue(F('3.1415926535897932384626') < a < b < F('3.1415926535897932384627'))
        for n in [8, 16, 32, 64]:
            lo, hi = c.jump(n)
            self.assertTrue(F('1.089') < lo <= hi < F('1.093'))
            self.assertLess(hi-lo, F(1, 10**16))
            self.assertLess(c.jump(n, True)[1], 1)

    def test_cut_bound(self):
        samples = [(1, F(3, 4)), (2, -F(1, 2)), (3, F(3, 4))]
        cuts = c.steps(samples, 2)
        self.assertEqual(max(abs(r) for t, r in cuts), F(3, 4))
        errors = []
        for values in combinations_with_replacement([0, F(1, 4), F(1, 2), 1], 3):
            readout = sum(w*values[j-1] for j, w in samples)
            self.assertTrue(0 <= readout <= 1)
            self.assertEqual(c.account(cuts, lambda t: values[t-1]), readout-values[1])
            errors.append(abs(readout-values[1]))
        self.assertEqual(max(errors), F(3, 4))
        self.assertEqual(sum(w for _, w in samples if w > 0), F(3, 2))
        with self.assertRaises(ValueError):
            c.steps(samples[:-1], 2)

    def test_same_probe(self):
        for n in [8, 16, 32, 64]:
            (lo, hi), a, b = p.pair(n)
            self.assertTrue(F('0.97') < lo <= hi < F('1.03'))
            self.assertLess(a*b, 0)
            direct, cosine, site, peak, fixed, mass = c.report(n)
            self.assertEqual((site, peak, fixed), (F(2, n), a, a))
            self.assertGreater(mass, abs(peak))
            self.assertLess(abs(cosine), abs(direct))
        self.assertTrue(a > 10**15 and b < -10**15)

    def test_signs_and_controls(self):
        for n in range(2, 32, 2):
            _, a, b = p.pair(n)
            self.assertEqual(abs(a-b), p.centre(n))
            self.assertTrue(a*b < 0 and abs(a) >= p.centre(n)/(n//2+1))
        for n in (2, 4, 8):
            for x in (F(-1), F(-2, 3), F(0), F(1, 2), F(1)):
                row = c.weights(n, x)
                self.assertEqual(sum(w*c.runge(t) for t, w in row)-c.runge(x),
                                 c.error(n, x))
                self.assertEqual(sum(w*t**n for t, w in row), x**n)
                if n == 2:
                    self.assertEqual(c.error(n, x), c.error(n, x, True))
        # Degree four Lobatto nodes have squares 0, 1/2 and 1.
        self.assertEqual(c.nodal(4, F(1, 2), True), 0)
        for bad in (-2, 0, 7):
            with self.assertRaises(ValueError):
                c.jump(bad)
            with self.assertRaises(ValueError):
                c.error(bad, F(1, 3))
