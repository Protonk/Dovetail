"""Controls for the two Astra sittings. No evaluation of a weighted integral."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations
from pathlib import Path
from unittest import TestCase

from astra import CLASSES, control, multipliers, reflection
from four import BASIS, N, tests

HERE = Path(__file__).resolve().parents[1]


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**j * a * determinant([r[:j]+r[j+1:] for r in rows[1:]])
               for j, a in enumerate(rows[0]))


class Visit(TestCase):
    def test_three_of_four(self):
        for triple in combinations(BASIS, 3):
            self.assertEqual(set(tests(triple)), set(range(1, 8)))
        self.assertNotIn(3, tests([BASIS[0], BASIS[0], BASIS[1]]))

    def test_translates(self):
        # This row is independently computed in Charles.test_hecke_and_lifts.
        z = [4, 4, 4, -16, 4]
        rows = [z[-j:]+z[:-j] for j in range(4)]
        for k in range(5):
            unit = [int(j == k) for j in range(5)]
            self.assertEqual(determinant(rows+[unit]), 32000)
        self.assertEqual(determinant(rows+[[1, -1, 0, 0, 0]]), 0)

    def test_reflection(self):
        self.assertEqual(sorted(a for row in CLASSES for a in row),
                         [a for a in range(25) if a % 5])
        for n, offset in ((N, 1), (389, 3)):
            r = reflection(n)
            self.assertEqual(r, [(offset-j) % 5 for j in range(5)])
            self.assertEqual([r[j] for j in r], list(range(5)))
        # Both zero and nonzero sums survive the centered second-moment symmetry.
        for row in ([1, 1, 2, -6, 2], [1, 1, 2, -5, 2]):
            self.assertEqual([row[j] for j in reflection(N)], row)
        self.assertNotEqual([1, 0, 0, 0, 0], [int(j == 0) for j in reflection(N)])

    def test_euler_factors(self):
        # Multiply the local Ramanujan-weighted series by 1 - A v + 5 v²,
        # checking the remaining coefficients at v=1/5. Terms past degree
        # three vanish by the ordinary good-prime recurrence.
        for a5, expected in [(-4, (-6, 20)), (-3, (-5, 11))]:
            self.assertEqual(multipliers(a5), expected)
            a = [1, a5]
            for _ in range(6):
                a.append(a5*a[-1]-5*a[-2])
            for h, factor in enumerate(expected, 1):
                terms = [x*(5**h*(i >= h)-5**(h-1)*(i >= h-1)) for i, x in enumerate(a)]
                terms += [0, 0]  # zero for the two negative subscripts
                p = [terms[i]-a5*terms[i-1]+5*terms[i-2] for i in range(len(a))]
                self.assertFalse(any(p[h+2:]))
                self.assertEqual(sum(F(t, 5**i) for i, t in enumerate(p)), factor)
        self.assertEqual(3*20+10*(-6), 0)
        self.assertNotEqual(3*20+9*(-6), 0)
        self.assertEqual(5*11+11*(-5), 0)

    def test_nonzero_control(self):
        with redirect_stdout(StringIO()) as out:
            boxes = control()
        self.assertEqual(out.getvalue(), (HERE / "reports/astra-01/control.txt").read_text())
        self.assertLess(boxes[1][1], 0)
        self.assertGreater(boxes[4][0], 0)
        for j in (0, 3):
            lo, hi = boxes[j]
            self.assertTrue(lo <= 0 <= hi)
            self.assertLess(max(-lo, hi), F(4, 6*24**2))
        self.assertTrue(sum(b[0] for b in boxes) <= 0 <= sum(b[1] for b in boxes))
