"""Independent arithmetic checks on the three Sol accounts in reports/sol-16."""
from fractions import Fraction as F
import unittest

from angle import VOLTAGE, UNIT, complex_power, current, meter, move, mul, norm2, relative
from angle import routes, squared


class Choices(unittest.TestCase):
    def test_east_with_a_test(self):
        points = [route[-1] for route in routes()]
        self.assertEqual([squared(p) for p in points], [(37, 0), (37, 0)])
        self.assertEqual([squared(move(p, (1, 0, 0))) for p in points], [(49, 0)]*2)

        def inside(p):
            # On these two endpoints, -1 < y < 3 with y = h sqrt(3).
            x, y, h = p
            self.assertEqual(y, 0)
            return 3*h*h < (9 if h >= 0 else 1)

        self.assertEqual([inside(p) for p in points], [True, False])
        for p in points:
            self.assertEqual(move(p, (1, 0, 0))[1:], p[1:])
        self.assertEqual([squared(move(p, (1 if inside(p) else 2, 0, 0)))
                          for p in points], [(49, 0), (63, 0)])
        # Choosing the vertical move by the hidden sign has a common value.
        self.assertEqual([squared(move(p, (0, -1 if p[2] > 0 else 1, 0)))
                          for p in points], [(38, -3)]*2)

    def test_two_branches(self):
        # Rows ordered by relative imaginary part -4, +4. Columns +4j, -4j.
        states = [current(1), current(-1)]
        self.assertEqual([meter(i) for i in states], [(360, 25)]*2)
        self.assertEqual([relative(i) for i in states], [(3, -4), (3, 4)])
        rows = [[norm2(move(i, mul(UNIT, (0, k)))) for k in (4, -4)] for i in states]
        self.assertEqual(rows, [[9, 73], [73, 9]])
        self.assertEqual([min(row) for row in rows], [9, 9])
        self.assertEqual([F(sum(row), 2) for row in rows], [41, 41])
        self.assertEqual(min(max(column) for column in zip(*rows)), 73)
        self.assertEqual(norm2(move(states[0], (0, 4))), 41)  # mismatched references
        for i in states:
            q = complex_power(VOLTAGE, i)[1]
            self.assertEqual(norm2(move(relative(i), (0, q/120))), 9)

    def test_change_the_voltage_angle(self):
        # Here the first lab current stays fixed as the voltage angle changes.
        # For 30 and 150 degrees the second lab current is -2 ± 2 sqrt(3) j.
        totals = [move((5, 0, 0), (-2, 0, h)) for h in (2, -2)]
        self.assertEqual([squared(p) for p in totals], [(21, 0)]*2)
        self.assertEqual([squared(move(p, (1, 0, 0))) for p in totals], [(28, 0)]*2)
        self.assertEqual([squared(move(p, (0, 1, 0))) for p in totals], [(22, 4), (22, -4)])

    def test_command_and_result(self):
        # One signed rotation, no feedback. Directions are degrees from east.
        bearings = (30, 120)
        commands = [90-theta for theta in bearings]
        self.assertEqual(commands, [60, -30])
        self.assertEqual([(theta+cmd) % 360 for theta, cmd in zip(bearings, commands)], [90, 90])
        self.assertFalse(any(all((theta+cmd) % 360 == 90 for theta in bearings)
                             for cmd in commands))
        self.assertEqual([(90-cmd) % 360 for cmd in commands], list(bearings))
