"""A new point, a new prime, and controls for passing to a finite layer."""
from contextlib import redirect_stdout
from io import StringIO
from math import comb
from pathlib import Path
from unittest import TestCase

import layer
import switch
from companions import count
from four import C as STEIN
from row import CUBIC as CONTROL

NOTES = Path(__file__).resolve().parents[1] / "notes"


def norm_det(p, f, g):
    """det(1 + gamma + ... + gamma^(p-1)) on Z[T]/(T²+fT+g), gamma=1+T."""
    a, b = 0, 0
    for i in reversed(range(p)):
        a, b = comb(p, i+1)-g*b, a-f*b
    return a*(a-f*b) + g*b*b


class Layer(TestCase):
    def test_point_and_record(self):
        with redirect_stdout(StringIO()) as out:
            layer.run()
        self.assertEqual(out.getvalue(), (NOTES / "layer-run.txt").read_text())
        self.assertNotEqual(layer.point(0, second=1)[2], (0,)*20)
        self.assertNotEqual(layer.point(0)[0], layer.point(1)[0])
        self.assertEqual(layer.point(0), layer.point(5))
        self.assertNotIn(3, layer.H)  # a count there would use the wrong residue field

    def test_prime_change(self):
        with redirect_stdout(StringIO()) as out:
            small, large, coeffs = switch.run()
        self.assertEqual(out.getvalue(), (NOTES / "switch-run.txt").read_text())
        self.assertEqual(coeffs[:3], [0, 0, 5])
        self.assertEqual((len(small), len(large)), (6, 42))
        self.assertEqual([count(c, 7) for c in (STEIN, CONTROL)], [13, 6])
        self.assertEqual([count(c, 5) for c in (STEIN, CONTROL)], [10, 10])

    def test_norm_on_rank_two(self):
        for p in (5, 7):
            for f in range(0, p*p, p):
                for g in range(0, p*p, p):
                    self.assertEqual(norm_det(p, f, g) % p**3, p*p)
        # For p=3 the cyclotomic polynomial Phi_3(1+T) is quadratic.
        self.assertEqual(norm_det(3, 3, 3), 0)

    def test_local_loss(self):
        self.assertEqual(layer.exponents(1, (0,)), [(0, 0, 0)])
        cases = layer.exponents(4, (0, 1))
        for e in range(5):
            self.assertEqual([d for v,d,_ in cases if v == e], [e % 2])
        # With the full local bound, parity alone allows two losses.
        self.assertEqual([d for e,d,_ in layer.exponents(4, (0, 1, 2)) if e == 2], [0, 2])

    def test_first_layer(self):
        for m in range(3):
            self.assertEqual(layer.selmer_log(2, m, 1, 1), 4)
            self.assertEqual(layer.selmer_log(2, m, 1, 3)-layer.selmer_log(2, m, 0, 3), 2)
        self.assertEqual(layer.selmer_log(2, 2, 1, 2), layer.selmer_log(2, 2, 0, 2))
        # Without the bound m<=2 even the 125 comparison could miss growth.
        self.assertEqual(layer.selmer_log(2, 3, 1, 3), layer.selmer_log(2, 3, 0, 3))
