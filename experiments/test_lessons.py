"""Small counterexamples to spending either lesson without its hypothesis."""
from fractions import Fraction as F
from itertools import product
import unittest


def sizes(n, m):
    group = list(product(range(n),range(m)))
    killed = {(x,y) for x,y in group if (5*x)%n == (5*y)%m == 0}
    image = {(5*x%n,5*y%m) for x,y in group if (25*x)%n == (25*y)%m == 0}
    return len(group), len(killed), len(image)


class Lessons(unittest.TestCase):
    def test_endpoint(self):
        period = F(1,6)
        value = F(1,144)
        self.assertEqual(value/period,F(1,24))
        self.assertLess(2*F(5,10**6),value)
        self.assertLess(2*F(1,10**6),F(1,100*24))

    def test_two_orders(self):
        # F(z) = 2 sum u_j z^j, each polynomial obeys all three readings.
        for order, u2 in [(2,F(1,2*10**9)), (4,F(0))]:
            polynomial = [0,0,2*u2,0,9]
            self.assertEqual(next(j for j,x in enumerate(polynomial) if x), order)
            for j,lo,hi in [(0,-1,1),(2,-221871,221871),(4,4076838,4888221)]:
                self.assertTrue(lo <= polynomial[j]*500000 <= hi)

    def test_same_first_level(self):
        self.assertEqual(sizes(5,5),(25,25,1))
        self.assertEqual(sizes(25,1),(25,5,5))  # cannot have s = 2
        self.assertEqual(sizes(25,5),(125,25,5))
        self.assertEqual(sizes(25,25),(625,25,25))


if __name__ == "__main__":
    unittest.main()
