"""Finite controls for zero recognition, Stein's quotient and Gross's points."""
from fractions import Fraction as F
from unittest import TestCase

from zero import (FORMS, OFFSETS, PRINTED, estimate, eta_exponent, fixed_form,
                  generators, germ, multiply, probes, same_multiplier)


class Zero(TestCase):
    def test_count_changes_and_read_back(self):
        # Each entry is the entire finite support of one binary stream.
        # Two first hits on one day give one revision, subsequent hits none.
        for wait in (1, 47):
            signals = ({0, 3}, set(), {0}, {3+wait})
            active = set()
            rows = [(0, len(signals))]
            for n in range(6+wait):
                active.update(j for j, s in enumerate(signals) if n in s)
                rows.append((len(active), len(signals)))
            changes = [t for t in range(1, len(rows)) if rows[t] != rows[t-1]]
            self.assertEqual(changes, [1, 4+wait])
            last = changes[-1]
            self.assertEqual([any(i < last for i in s) for s in signals],
                             [True, False, True, True])
            self.assertEqual(rows[last-1], (2, 4))
            self.assertEqual(rows[last], (3, 4))

    def test_message_dependent_radius(self):
        # A message n allows x = 0 or 2^(-n). The endpoints matter.
        for n in (0, 1, 10, 100):
            possible = (F(0), F(1, 2**n))
            r = F(1, 2**(n+1))
            self.assertEqual([x for x in possible if abs(x) <= r], [0])
            self.assertEqual([x for x in possible if abs(x) <= 2*r], list(possible))
            self.assertLess(F(1, 2**(n+2)), r)  # a rival if n is hidden

    def test_every_sample_agrees_exactly(self):
        self.assertEqual(len(probes(OFFSETS)), 8)
        fresh = F(1, 10**12)
        for ts in (OFFSETS, OFFSETS + (fresh,)):
            four, two = (germ(ts, e) for e in (0, F(1, 10**9)))
            for z in probes(ts):
                self.assertEqual(four(z), 9*z**4)
                self.assertEqual(four(z), two(z))
            for t in ts:
                self.assertEqual(estimate(two, t), 4+6*t+4*t*t+t**3)
        # Keep the original pair for a probe omitted from its construction.
        self.assertEqual(round(estimate(germ(OFFSETS, 0), fresh)), 4)
        self.assertEqual(round(estimate(germ(OFFSETS, F(1, 10**9)), fresh)), 2)

    def test_quartic_coefficient_unchanged(self):
        # One offset gives two nodes. Expand the correction in y = z^2.
        t, eps = F(1, 2), F(1, 10**9)
        a, b = 1/t**2, 1/(t+t*t)**2
        for z in (F(1, 3), F(-1, 3), F(2)):
            y = z*z
            self.assertEqual(germ([t], eps)(z),
                             eps*y + 9*y**2 - eps*(a*a+a*b+b*b)*y**3 + eps*a*b*(a+b)*y**4)

    def test_three_matrices(self):
        self.assertNotEqual(tuple(map(fixed_form, PRINTED)), FORMS)
        for (A, B, C), i in zip(FORMS, (0, 2, 1)):
            m = PRINTED[i]
            self.assertEqual(fixed_form(m), (A, B, C))
            self.assertEqual(B*B-4*A*C, -139)
            self.assertEqual(B % 74, 3)
            self.assertEqual(74*m[3]-B, -3)  # cz+d = (-3 + sqrt(-139))/74
            self.assertEqual(eta_exponent(m), 6)
            # Negating the matrix changes both signs and preserves the action.
            self.assertEqual(eta_exponent(tuple(-a for a in m)), 0)

    def test_companion_factor(self):
        # Exact coefficients through degree two, centered at the critical point.
        def quadratic(f, h):
            return sum(f[i]*h[2-i] for i in range(3))

        for c in (0, -2, F(1, 10**9)):
            self.assertEqual(quadratic((0, 0, c), (3, 2, -5)), 3*c)
        self.assertEqual(quadratic((0, 0, 1), (0, 0, 1)), 0)  # companion vanishes
        self.assertEqual(quadratic((0, 1, 1), (1, -1, 0)), 0)  # first derivative survives

    def test_modularity(self):
        s, t = (0, -1, 1, 0), (1, 1, 0, 1)
        self.assertEqual((eta_exponent(s), eta_exponent(t)), (9, 1))
        self.assertEqual(eta_exponent(multiply(s, s)), 6)
        with self.assertRaises(ValueError):
            eta_exponent((1, 0, 0, 37))
        rows = list(generators())
        self.assertEqual(len(rows), 76)
        self.assertTrue(all(same_multiplier(m) for m in rows))
        # At level 2 the transformation T would require chi(T) = chi(T^2).
        self.assertNotEqual(eta_exponent(t), eta_exponent(multiply(t, t)))
