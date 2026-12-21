"""Exact signed-difference and grid controls."""
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys
import unittest
from other_end import PULSE, TWELVE, TWICE, pair
from reflection import gap, repeat, required_sum, shift, signed


class Reflection(unittest.TestCase):
    def test_two_signed_readings(self):
        half = shift(TWELVE, F(1, 2))
        third = shift(TWELVE, F(1, 3))
        scaled = shift(third, 0, F(3, 2))
        self.assertEqual(signed(half, 0, 1), (-12, 12))
        self.assertEqual(signed(third, 0, 1), (-8, 12))
        self.assertEqual(signed(scaled, 0, 1), (-12, 18))
        self.assertEqual(repeat(*signed(half, 0, 1)), 1)
        for rival in (third, scaled):
            self.assertEqual(repeat(*signed(rival, 0, 1)), "none")
        self.assertEqual(pair(half, 5, 0), (F(1, 32), F(-79, 32)))
        self.assertEqual(pair(half, 5, 1), (F(79, 32), F(-1, 32)))
        self.assertEqual(gap(half, 5, 0), gap(half, 5, 1))
        self.assertTrue(all(a != b for a, b in
                            zip(pair(half, 5, 0), pair(half, 5, 1))))

    def test_stride_and_origin(self):
        half = shift(TWELVE, F(1, 2))
        first, bend = signed(half, 0, 1)
        self.assertEqual(repeat(first, bend, 0, 2), "none")
        self.assertEqual(repeat(first, bend, 2, 3), -1)
        self.assertEqual(gap(half, 5, -1), gap(half, 5, 2))
        self.assertEqual(signed(half, 2, 3), (3*(first+4*bend), 9*bend))

    def test_half_step(self):
        quarter = shift(TWELVE, F(1, 4))
        first, bend = signed(quarter, 0, 1)
        self.assertEqual(signed(quarter, F(1, 2), 1), (first+bend, bend))
        self.assertEqual(repeat(first, bend), "none")
        self.assertEqual(repeat(first+bend, bend), "none")
        self.assertEqual(repeat(*signed(quarter, 0, F(1, 2))), 1)
        self.assertEqual(gap(quarter, 5, 0), gap(quarter, 5, F(1, 2)))

    def test_degenerate(self):
        self.assertEqual(repeat(*signed(TWICE, 0, 1)), "all")
        linear = PULSE + shift(PULSE, 1, -1)
        self.assertEqual(signed(linear, 0, 1), (2, 0))
        self.assertEqual(repeat(*signed(linear, 0, 1)), "none")

    def test_missing_hypothesis(self):
        single = ((0, 1),)
        self.assertEqual(repeat(*signed(single, 1, 1)), "none")
        self.assertEqual(gap(single, 5, -1), gap(single, 5, 1))


    def test_exact_rational_grid(self):
        self.assertEqual(required_sum(F(-1, 3), F(2, 3)), F(1, 2))
        self.assertEqual(repeat(F(-1, 3), F(2, 3), F(0), F(1, 2)), 1)
        self.assertEqual(repeat(-2**100, 1), 2**100)
        self.assertEqual(repeat(0, 1), 0)
        with self.assertRaises(ValueError):
            repeat(0, 0, stride=0)


class CommandLine(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run([sys.executable, "-B",
                               str(Path(__file__).with_name("reflection.py")), *args],
                              capture_output=True, text=True)

    def test_exact_inputs(self):
        cases = [
            (("-12", "12", "--origin", "2", "--stride", "3"),
             "sites in original grid units are 2 and -1."),
            (("--stride", "1/2", "--", "-1/3", "2/3"),
             "sites in original grid units are 0 and 1/2."),
            (("--", "-1/3", "2/3"), "Required sum 1/2"),
            (("0", "1"), "indices -1 and 1 tie."),
            (("0", "0"), "Every pair of distinct integer indices ties."),
            (("1", "0"), "No distinct integer indices tie"),
            ((), "constant F B 0 0 sum all"),
        ]
        for args, expected in cases:
            result = self.invoke(*args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(expected, result.stdout)

    def test_invalid_inputs(self):
        for args in (("1/0", "2"), ("NaN", "2"), ("1",), ("1", "2", "3"),
                     ("1", "2", "--stride", "0"), ("--origin", "1"),
                     ("1", "2", "--stride", "-1")):
            result = self.invoke(*args)
            self.assertEqual(result.returncode, 2, args)
            self.assertIn("error:", result.stderr)
            self.assertNotIn("Traceback", result.stderr)
