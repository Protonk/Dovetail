"""Carry the forced-choice, transport and symmetric-reading promises together."""
from fractions import Fraction as F
import unittest

from carry import (MODELS, SYNTHETIC_C, SYNTHETIC_U, coefficient, forced_actions,
                   predicted_signed, reading, synthetic_readings, transport_box)
from three_visits import add, scale
from transport import M0, R, absolute
from which_ten import value


class Carry(unittest.TestCase):
    def test_models_and_hidden_transport(self):
        for n in (0, 280):
            self.assertEqual(forced_actions(MODELS[0], n), (1, 1))
            self.assertEqual(forced_actions(MODELS[1], n), (0, 1))
        second = scale(2, M0)
        far = add(second, scale(280, R))
        self.assertEqual(reading(second), reading(far))
        for p in (5, 11, 13, 17, 19, 53):
            self.assertEqual(value(p, second), value(p, far))
        zero = [absolute(transport_box(0, forced_actions(h, 0))) for h in MODELS]
        self.assertEqual(*zero)
        far_boxes = [absolute(transport_box(280, forced_actions(h, 280))) for h in MODELS]
        self.assertGreater(far_boxes[0].lo-far_boxes[1].hi, 10)


    def test_every_report_wrong_but_diagnostic_survives(self):
        for n in (0, 280):
            for model in MODELS:
                T = n*SYNTHETIC_C+coefficient(forced_actions(model, n))*SYNTHETIC_U
                for radius in (1, 2):
                    truth = synthetic_readings(T, radius)
                    for reversal in (False, True):
                        false = synthetic_readings(T, radius, corrupt=True, reverse=reversal)
                        self.assertTrue(all(a != b for a, b in zip(truth, false)))
                        self.assertEqual(abs(predicted_signed(false, radius)), abs(T))

    def test_midpoint_and_independent_error(self):
        T = 280*SYNTHETIC_C+SYNTHETIC_U
        incorrect = synthetic_readings(T, 2, center=1, corrupt=True)
        self.assertEqual(predicted_signed(incorrect, 2), T-2*(SYNTHETIC_C-1))
        self.assertNotEqual(abs(predicted_signed(incorrect, 2)), abs(T))
        minus, plus = synthetic_readings(T, 2)
        self.assertNotEqual(predicted_signed((minus+1, plus+2), 2), T)


    def test_error_difference_bound_and_coherent_forgery(self):
        radius = 2
        T = 280*SYNTHETIC_C+SYNTHETIC_U
        rival_T = 280*SYNTHETIC_C-SYNTHETIC_U
        minus, plus = synthetic_readings(T, radius)
        common = 10**12
        for difference in (20, 21):
            false = (minus+common, plus+common+difference)
            bound = F(difference, 2*radius)
            for ordered in (false, false[::-1]):
                magnitude = abs(predicted_signed(ordered, radius))
                self.assertEqual(abs(magnitude-abs(T)), bound)
                self.assertEqual(2*bound <= 10, difference == 20)
                self.assertLessEqual(magnitude-bound, abs(T))
                # A wider interval need not merge even these two movements.
                self.assertLess(magnitude+bound, abs(rival_T))

        # A coherent affine error can reproduce every value of the other ruler.
        slope_error = rival_T-T
        for radius in (1, 2, 7):
            minus, plus = synthetic_readings(T, radius)
            forged = (minus-slope_error*radius, plus+slope_error*radius)
            self.assertEqual(forged, synthetic_readings(rival_T, radius))
            self.assertEqual(abs(predicted_signed(forged, radius)), abs(rival_T))
