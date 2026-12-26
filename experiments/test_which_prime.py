"""Finite controls for the circle game, including changes to what is sent."""
import unittest
from fractions import Fraction
from itertools import combinations

import which_prime as game


class WhichPrime(unittest.TestCase):
    def test_readings(self):
        game.check_file(2, 7, 11, game.TWELVE)
        self.assertEqual(game.cyclic_order(game.TWELVE), [2,5,8,11,4,10,0,3,6,9,1,7])
        for t in game.TWELVE:
            for p in (7,11):
                x, y = game.reduce_at(t, p)
                self.assertEqual((x*x + y*y) % p, 1)
                inverse = y * pow(1+x, -1, p) % p
                self.assertEqual(inverse, t.numerator * pow(t.denominator,-1,p) % p)

    def test_markings(self):
        ts = game.TWELVE
        order = game.cyclic_order(ts)
        evens = sum(1 << i for i in range(0,12,2))
        for primes, count, price in [([7],64,1), ([11],64,1), ([7,11],2,4)]:
            masks = game.working_masks(12, game.collisions(ts, primes))
            self.assertEqual(len(masks), count)
            self.assertEqual(min(game.price(game.marking(m,12), order) for m in masks), price)
        self.assertEqual(set(masks), {evens, 4095 ^ evens})
        values = [game.quartic(t) for t in ts]
        self.assertTrue(all(values))
        self.assertEqual([v > 0 for v in values], game.marking(evens,12))

    def test_line_construction(self):
        ts = game.TWELVE
        order = game.cyclic_order(ts)
        for mask in range(4096):
            bits = game.marking(mask,12)
            sign, lines = game.realize(ts, bits)
            self.assertEqual(len(lines), game.price(bits, order))
            values = [sign * game.evaluate(lines,t) for t in ts]
            self.assertTrue(all(values))
            self.assertEqual([v > 0 for v in values], bits)

    def test_erased_tag(self):
        merged = game.collisions(game.TWELVE, [7,11], tagged=False)
        self.assertTrue(set(combinations([0,1,2], 2)) <= merged)
        self.assertEqual(game.working_masks(12, merged), [])

    def test_additions(self):
        with self.assertRaisesRegex(ValueError, "no affine reduction"):
            game.reduce_at(game.TWELVE[1], 5)
        for primes, extra in [([7,11,3], ()), ([7,11], (Fraction(77),))]:
            ts = game.TWELVE + extra
            self.assertEqual(game.working_masks(len(ts), game.collisions(ts, primes)), [])

    def test_chart_wrap(self):
        for values in ((2,3,4), (-5,-4,-3)):
            ts = tuple(map(Fraction, values))
            bits = [False,False,True]
            sign, lines = game.realize(ts, bits)
            self.assertEqual([sign*game.evaluate(lines,t) > 0 for t in ts], bits)

    def test_extreme(self):
        for k in range(1,11):
            p, q, ts = game.family(k, game.EIGHT)
            self.assertTrue((4*k)**2+1 < p < q)
            game.check_file(k, p, q, ts, game.EIGHT)
            self.assertEqual([i % 2 for i in game.cyclic_order(ts)], [0,1] * (4*k))

    def test_family(self):
        with self.assertRaises(ValueError):
            game.family(0)
        for k in range(1,11):
            p, q, ts = game.family(k)
            self.assertTrue((3*k)**2+1 < p < q)
            game.check_file(k, p, q, ts)
            for i,t in enumerate(ts):
                self.assertEqual(t.numerator % p, (i//2 * t.denominator) % p)
                self.assertEqual(t.numerator % q, (((i-1) % (6*k))//2 * t.denominator) % q)


if __name__ == "__main__":
    unittest.main()
