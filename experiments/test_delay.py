"""Finite controls for notes/delay.md. No Selmer data are asserted for d=409."""
from fractions import Fraction
from itertools import product
import unittest

from reader import prime


def coefficients(t, modulus):
    assert t%4 == 1
    return tuple(a%modulus for a in (0,t,1,-2*t*t,(t**3-1)//4))


def cap(free, lengths, depth):
    return free + sum(length >= depth for length in lengths)


class Delay(unittest.TestCase):
    def test_change_of_model(self):
        d, z, m = 409, 13, 8*9*5
        self.assertTrue(prime(d) and d%8 == 1)
        for p in (3,5,389):
            self.assertEqual(pow(d,(p-1)//2,p),1)
        t = d*z*z
        self.assertEqual(t%(4*m),1)
        self.assertEqual(coefficients(t,m),coefficients(1,m))
        self.assertNotEqual(coefficients(d,m),coefficients(1,m))
        # t = 1 mod M alone can lose two bits of the constant coefficient.
        self.assertNotEqual(coefficients(1+m,m),coefficients(1,m))

    def test_one_more_level(self):
        for m in range(1,7):
            for j in range(1,m+2):
                self.assertEqual(cap(2,[],j) == cap(0,[m,m],j), j <= m)
                # Compare the groups killed by 2^j, using their cyclic lengths.
                self.assertEqual([j,j] == [min(j,m)]*2, j <= m)

    def test_alternating_step(self):
        # The matrices [[0,b],[b,0]] over F_2. Staying and dropping each cost 1/2.
        for m in range(1,7):
            cases = list(product(range(2), repeat=m))
            hits = sum(bits.index(1) == m-1 for bits in cases if 1 in bits)
            self.assertEqual(Fraction(hits,len(cases)),Fraction(1,2**m))
            self.assertEqual(sum(1 not in bits for bits in cases),1)  # still 2 at m+1


if __name__ == "__main__":
    unittest.main()
