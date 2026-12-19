"""Controls for the rank reformulation and the distinction between classes and signs."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, product
from pathlib import Path
from unittest import TestCase

from companions import plus, rhs
import directions as d
import which_ten as w


class Directions(TestCase):
    def test_replay(self):
        with redirect_stdout(StringIO()) as buf:
            d.run()
        self.assertEqual(buf.getvalue(), (Path(__file__).resolve().parents[1] /
                                          "notes/directions-run.txt").read_text())

    def test_kernel_witnesses(self):
        def support(v):
            return {p for p in d.ORDER if w.value(p, v) not in d.quotient(p)[None]}
        self.assertEqual(support((-1, -1, 0, 1)), {5, 11})
        self.assertEqual(support((0, -1, 1, 0)), {11, 13})
        self.assertIn(17, support((0, -1, 0, 1)))  # dropping P1 breaks the cancellation
        q = d.quotient(17)
        self.assertEqual(len({q[w.value(17, (a,b,0,0))] for a,b in product((0,1), repeat=2)}), 4)
        self.assertEqual(w.sign(17, None), w.sign(17, (7,7)))
        self.assertNotEqual(q[None], q[(7,7)])

    def test_actual_halves(self):
        # The halves of (0,0) on y^2=x^3+x have (x^2-1)^2=0.
        # Both abscissas are rational. Neither 2 nor -2 is a rational square.
        curve = (0, 1, 0)
        self.assertEqual([rhs(curve, x) for x in (1,-1)], [2,-2])
        for p, expected in ((5, []), (7, [(1,3), (1,4)])):
            halves = [(x,y) for x,y in product(range(p), repeat=2)
                      if (y*y-rhs(curve, x)) % p == 0 and
                      plus((x,y), (x,y), p, curve) == (0,0)]
            self.assertEqual(halves, expected)

    def test_four_matters(self):
        # Three two-point orbits of the Klein four group. No common fixed
        # point, yet every element fixes an entire pair.
        flips = {(a,b,a^b) for a,b in product((0,1), repeat=2)}
        self.assertTrue(all(0 in row for row in flips))
        self.assertTrue(all(1 in column for column in zip(*flips)))
        self.assertTrue(all((1,1) in set(zip(c1,c2)) for c1,c2 in
                            combinations(zip(*flips), 2)))
