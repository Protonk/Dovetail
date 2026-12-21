"""Exact controls for the three-reading certificate (full canonical x-height)."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import subprocess
import sys
import unittest

from one_height import ruler
from gaps import both_grids, coefficients, three_readings
from paired import coordinates, label


def nearest_center(b, c):
    """One integer minimizing the quadratic, including at half-integers."""
    return (-b / (2*c) + F(1, 2)) // 1


def smallest_gap(b, c):
    """Exact minimum for integer positions, with c > 0."""
    if c <= 0:
        raise ValueError("positive quadratic coefficient required")
    m = nearest_center(b, c)
    linear = b + 2*c*m
    return three_readings(c-linear, 0, c+linear).distance


class GapTests(unittest.TestCase):
    def test_rational_rulers(self):
        # Finite controls for the unrestricted statement in Gaps.v.
        for c in map(F, (5, 8, 10, 11)):
            for b in (F(n, 2) for n in range(-48, 49)):
                m = nearest_center(b, c)
                q = lambda t: F(11) + b*t + c*t*t
                trial = min(abs(q(i)-q(j))
                            for i, j in combinations(range(m-6, m+7), 2))
                one = three_readings(q(m-1), q(m), q(m+1))
                self.assertEqual(one.distance, trial)
                i, j = one.pair
                self.assertEqual(abs(q(m+i)-q(m+j)), trial)
                both = both_grids(q(m-1), q(m), q(m+1))
                offset = F(1, 2) if both.half_shifted else F(0)
                i, j = both.pair
                self.assertEqual(abs(q(m+i+offset)-q(m+j+offset)), both.distance)
                z = (-b/c)//1
                self.assertEqual(both.distance, min(abs(b+c*z), abs(b+c*(z+1))))
        # The minimum over a half-step pair is the unweighted lattice
        # distance. This control checks even, odd and halfway residues.
        for c in map(F, (5, 8, 10, 11)):
            for b in (F(n, 2) for n in range(-48, 49)):
                z = (-b / c) // 1
                distance = min(abs(b+c*z), abs(b+c*(z+1)))
                self.assertEqual(min(smallest_gap(b, c),
                                     smallest_gap(b+c, c)), distance)
        # Same distance to cZ, opposite answer.
        self.assertEqual(smallest_gap(F(3), F(10)), 6)
        self.assertEqual(smallest_gap(F(13), F(10)), 3)
        # Even sum, odd sum, midpoint and a tie.
        self.assertEqual(smallest_gap(F(5, 2), F(10)), 5)
        self.assertEqual(smallest_gap(F(3), F(8)), 5)
        self.assertEqual(smallest_gap(F(5), F(10)), 5)
        self.assertEqual(smallest_gap(F(10), F(10)), 0)

    def test_input_contract(self):
        self.assertEqual(three_readings("15/2", "0", "25/2").distance, 5)
        self.assertEqual(both_grids("15/2", "0", "25/2").distance, F(5, 2))
        self.assertFalse(three_readings("15/2", "0", "25/2").distance > 5)
        self.assertEqual(both_grids(5, 0, 15).distance, 5)
        self.assertFalse(both_grids(5, 0, 15).distance > 5)
        large = 10**100
        self.assertEqual(three_readings(str(large+7), str(large), str(large+13)).distance, 6)
        self.assertEqual(coefficients("7/3", "0", "11/3"), (F(2, 3), F(3)))
        with self.assertRaises(ValueError):
            three_readings(0, 1, 3)
        with self.assertRaises(ValueError):
            both_grids(0, 0, 0)

    def test_cli(self):
        command = [sys.executable, "-B", str(Path(__file__).with_name("gaps.py"))]
        for args in (["abc", "0", "1"], ["1/0", "0", "1"],
                     ["7", "0", "13", "--threshold", "1/0"]):
            result = subprocess.run(command+args, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("invalid rational number", result.stderr)
            self.assertNotIn("Traceback", result.stderr)
        result = subprocess.run(
            command+["--threshold", "1", "--", "-7/2", "-5", "1/2"],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("minimum 3/2", result.stdout)
        self.assertIn("strictly greater than 1: True", result.stdout)

    def test_coupled_choice(self):
        # Actual paired coordinates, then the signed differences on the
        # chosen first ruler. Both departures have label 1 and stay.
        p = (-3, 0, 0, 0)
        partner = (-3, -3, 1, 0)
        for point in (p, partner):
            a, b, _ = coordinates(point)
            self.assertEqual(label(a, b), 1)

        _, b, c = ruler(5, p)
        first, bend = b.scale(2), c.scale(2)
        self.assertTrue(-8 < first.lo <= first.hi < -6)
        self.assertTrue(250 < bend.lo <= bend.hi < 256)
        # z=0 fails the paired threshold 2d=10, and the actual
        # consecutive witness occurs on the half-step partner.
        shifted_first = first + bend
        self.assertTrue(242 < shifted_first.lo <= shifted_first.hi < 250)
        self.assertTrue(3 < -b.hi <= -b.lo < 4)
        print("paired labels 1, 1; stay; signed F in (-8,-6), B in (250,256)")
        print("z=0 fails paired threshold 10, partner gap in (3,4)")

    def test_curve(self):
        # Freeze Stein's equation, P=-3P1 and D=2(P3-3P2), stage 5.
        # Six full height enclosures use 64 bits, 18 log terms and
        # outward rounding to 12 decimals on half heights, then double.
        # The full-height omitted tail is at most 8/4**5.
        _, b, c = ruler(5, (-3, 0, 0, 0))
        self.assertGreater(b.lo, -4)
        self.assertLess(b.hi, -3)
        self.assertGreater(c.lo, 125)
        self.assertLess(c.hi, 128)
        # m=0 is a minimum; the gap at -1,1 is -2B; other two >121.
        self.assertGreater(c.lo+b.lo, 121)
        self.assertGreater(c.lo-b.hi, 121)
        self.assertGreater(-2*b.hi, 6)
        self.assertLess(-2*b.lo, 8)
        # Adding R=P3-3P2 changes B by exactly c by the height law.
        # The nearby odd sum -1 now has a gap of |B|.
        self.assertGreater(-b.hi, 3)
        self.assertLess(-b.lo, 4)
        # Independent expansion of the new coefficient also verifies
        # that the translated prediction intersects its direct enclosure.
        _, shifted, _ = ruler(5, (-3, -3, 1, 0))
        predicted = b + c
        self.assertLessEqual(max(shifted.lo, predicted.lo),
                             min(shifted.hi, predicted.hi))
        print("stage 5, B =", b, "c =", c)
        print("gap at P in (6,8); gap at P+R in (3,4)")


if __name__ == "__main__":
    unittest.main()
