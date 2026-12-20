from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from pathlib import Path
import unittest

import angle as a
import angle_blocks as b
from crossings import after
from shared_heights import paired


ARCHIVE = Path(__file__).resolve().parents[1] / "reports/third-direction"


class Readings(unittest.TestCase):
    def test_first_replay(self):
        out = StringIO()
        with redirect_stdout(out):
            a.report(1, 0, 4)
            a.report(0, 1, 4)
        self.assertEqual(out.getvalue(), (ARCHIVE/"turns-first.txt").read_text())
        out = StringIO()
        with redirect_stdout(out):
            b.report()
        self.assertEqual(out.getvalue(), (ARCHIVE/"copies-first.txt").read_text())

    def test_orientation(self):
        for p in a.routes():
            self.assertEqual(a.squared(p[-1]), (37, 0))
            self.assertEqual(a.squared(a.move(p[-1], (-8, 0, 0))), (13, 0))
            self.assertEqual(after([(1, 0, 0)], a.move, a.squared)(p[-1]), (49, 0))
        self.assertEqual(a.separate(0, 1), [(2, 2, (38, 3), (38, -3))])
        for x, y in product((0, 1, F(-3, 2)), repeat=2):
            self.assertEqual(bool(a.separate(x, y)), y != 0)

    def test_chords_and_two_triangles(self):
        for x, y in ((2, 8), (4, 4)):
            self.assertEqual(x*y, 5**2-3**2)
        # Put the foot of the altitude at zero. A is 4*sqrt(3) units
        # to the left. Both choices of B are to the right of A.
        self.assertEqual(a.squared((4, 0, 4)), (64, 0))
        for d in (-3, 3):
            self.assertEqual(a.squared((d, 4, 0)), (25, 0))
            self.assertGreater(48, d*d)

    def test_overwrite(self):
        self.assertEqual(list(a.overwrite()), [(60, ((37, 0), (9, 0), (13, 0))),
                                                (120, ((13, 0), (9, 0), (7, 0)))])

    def test_loss_before_inverse_cosine(self):
        def cosine(c):
            return 1-c*c/2
        c = F(1, 2**30)
        self.assertLess(1-cosine(c), F(1, 2**54))
        self.assertLess(cosine(c), 1)
        self.assertEqual(float(cosine(c)), 1)
        self.assertLess(float(cosine(F(1, 2**26))), 1)

    def test_exact_loss_and_one_rounding(self):
        # The same two turns followed by a common shift to baseline one.
        # Round the exact squared distance just once.
        def records(u):
            return tuple(u*u + 9 + u*t for t in (3, -3))

        self.assertEqual(records(0), (9, 9))
        self.assertEqual(records(1), (13, 7))
        for exponent in (55, 56):
            u = 2**exponent
            high, low = records(u)
            self.assertEqual(high-low, 6*u)
            # The spacing below u^2 is half the spacing above it.
            gap = 2**(2*exponent-53)
            self.assertLess(high-u*u, gap)
            self.assertEqual(float(high), u*u)
            self.assertEqual(2*(u*u-low) < gap, exponent == 56)
            self.assertEqual(float(low), u*u if exponent == 56 else u*u-gap)

        sides = (F(1, 2**30), F(1, 2**29))
        self.assertEqual({float(1-c*c/2) for c in sides}, {1.0})
        self.assertEqual({float(c/2) for c in sides}, {F(1, 2**31), F(1, 2**30)})

    def test_two_clocks(self):
        self.assertEqual(a.mul((120, 0), a.UNIT), a.VOLTAGE)
        extra = a.div(a.VOLTAGE, (0, -30))
        self.assertEqual(a.relative(extra), (0, 4))
        for sign in (1, -1):
            i = a.current(sign)
            self.assertEqual(a.mul(i, (F(72, 5), sign*F(96, 5))), a.VOLTAGE)
            self.assertEqual(a.relative(i), (3, -4*sign))
            self.assertEqual(a.meter(i), (360, 25))
            self.assertEqual(a.complex_power(a.VOLTAGE, i), (360, 480*sign))
            self.assertEqual(a.norm2(a.move(i, extra)), 41-32*sign)
            for phase in ((0, 1), a.UNIT, (F(-5, 13), F(12, 13))):
                self.assertEqual(a.complex_power(a.mul(a.VOLTAGE, phase), a.mul(i, phase)),
                                 a.complex_power(a.VOLTAGE, i))
        self.assertEqual(a.norm2(a.move(a.current(1), (0, 4))), 41)
        self.assertEqual(a.instantaneous_zero(a.VOLTAGE, a.current(1)), 720)
        self.assertEqual(a.instantaneous_zero((-96, 72), (0, 5)), 0)


class Repetition(unittest.TestCase):
    def test_mixed_terms(self):
        # Recover the price comparison from the Euclidean four-point expression.
        for a1, a2, b1, b2 in product(range(-2, 3), repeat=4):
            ps = (a1, a2, b1, b2)
            contrast = (a1-b2)**2+(a2-b1)**2-(a1-b1)**2-(a2-b2)**2
            self.assertEqual(contrast, 2*(a1-a2)*(b1-b2))
            self.assertEqual(paired(F(1, 32), ps)[1]-paired(0, ps)[1], F(contrast, 32))

    def test_balance(self):
        e = F(1, 8)
        f = b.dense(F(1, 32))

        def perturbed(x):
            return f(x) + e*max(map(abs, x))**2

        for i, j, k in product((-1, 0, 1), repeat=3):
            x, y, z = (i, 0, 0), (0, j, 0), (0, 0, k)
            self.assertEqual(b.defect(f, x, y, z), (0, 0))
            u, v = b.defect(perturbed, x, y, z)
            self.assertEqual(u, v)
            self.assertTrue(-2*e <= u <= 3*e)
        self.assertEqual(u, e)
        # Evenness is used. An odd cubic need not obey the identity.
        u, v = b.defect(lambda t: sum(t)**3, x, y, z)
        self.assertNotEqual(u, v)

    def test_size_and_symmetry(self):
        # The first off-diagonal entry in the table of cross pairs.
        x1, y2 = (1, 0, 0, 0), (0, 0, 0, 1)
        self.assertEqual(b.mixed(b.dense(F(1, 32)), x1, y2), F(1, 16))
        self.assertEqual(b.mixed(b.matched(F(1, 32)), x1, y2), 0)
        for n in b.SIZES:
            single, both, cost = b.copies(b.dense(F(1, n)), n)
            self.assertEqual(single, F(2, n))
            self.assertEqual(both, n*n*single)
            self.assertEqual(cost, 3-F(1, n))
            single, both, cost = b.copies(b.dense(F(1, 32)), n)
            self.assertEqual(both, n*n*single)
            self.assertEqual(cost <= 3, n <= 32)
            single, both, cost = b.copies(b.matched(F(1, 32)), n)
            self.assertEqual(both, n*single)
            self.assertEqual(cost, F(33, 32))
