"""Archive controls for reports/tie/price.md, conditional on that class's weights.

All checks are finite identities over fractions. No instructions are sampled.
"""
from fractions import Fraction as F
from itertools import product
import unittest


def depth(k, harmonic=False):
    """First head on flip k. At zero depth say rival without a purchase."""
    return 2**(k-1)-1 if harmonic else k-1


def edge(h, harmonic=False):
    k = 2
    while depth(k,harmonic) <= h:
        k += 1
    return F(1,2**(k-1))  # sum every remaining win past h


class Tie(unittest.TestCase):
    def test_prefix(self):
        for n in range(1,10):
            words = list(product((0,1),repeat=n))
            self.assertEqual(sum(1 not in w for w in words),1)
            self.assertEqual(sum(w.index(1) > 0 for w in words if 1 in w),
                             2**(n-1)-1)
        self.assertEqual(F(1,2)+edge(2),F(5,8))
        # A cap at two loses the edge against height two.
        self.assertTrue(all(min(depth(k),2) <= 2 for k in range(1,10)))
        self.assertGreater(depth(4),2)

    def test_receipt(self):
        for h in range(16):
            self.assertEqual(edge(h),F(1,2**(h+1)))
            for m in range(1,8):
                diluted = edge(h)/2**m
                self.assertTrue(0 < diluted < edge(h))  # only the unpriced tie survives
        for n in range(1,16):
            cost = sum(F(depth(k),2**k) for k in range(1,n+1))
            self.assertEqual(cost+F(n+1,2**n),1)
            flips = sum(F(k,2**k) for k in range(1,n+1))
            self.assertEqual(flips+F(n+2,2**n),2)

    def test_swap(self):
        # Unconditional mass at each paid depth. The free half always wins on a rival.
        for n in range(4,13):
            paid = {j: F(1,2**(j+1)) for j in range(1,n+1)}
            tail = F(1,2**(n+1))   # all j > n
            paid[3] += paid.pop(2)
            self.assertEqual(sum(paid.values())+tail,F(1,2))
            self.assertEqual(sum(j*p for j,p in paid.items())+(n+2)*tail,F(9,8))
            required = [edge(h) for h in range(n+1)]
            required[1],required[2] = required[2],required[1]
            self.assertEqual(sum(required)+tail,1)
            for h in range(n+1):
                wins = sum(p for j,p in paid.items() if j > h)+tail
                self.assertEqual(wins,max(required[h:]))
                self.assertGreaterEqual(wins,required[h])
                if h == 1:
                    self.assertGreater(wins,required[h])
            # A backwards count is invisible at 2. Break the symmetry at 0 and 3.
            for h,right,backwards in [(0,1,F(1,2)),(2,F(3,4),F(3,4)),(3,F(9,16),F(15,16))]:
                actual = F(1,2)+tail+sum(p for j,p in paid.items() if j > h)
                inverted = F(1,2)+sum(p for j,p in paid.items() if j <= h)
                self.assertEqual((actual,inverted),(right,backwards))
        self.assertLess(F(1,2)+edge(2),F(3,4))  # unmodified rule fails

    def test_empty_bag(self):
        # Allow a free reference answer instead of depth 1, only if 0 is excluded.
        self.assertEqual(1-edge(1),F(3,4))
        self.assertEqual(edge(0)-edge(1),F(1,4))
        self.assertLess(F(1,2)+edge(1),1)
        for h in range(1,10):
            self.assertEqual(sum(F(1,2**(j+1)) for j in range(h+1,11))+F(1,2**11),edge(h))
        # P(0 | 2n) for the alternating case. The product stays away from zero.
        p = 1
        for k in range(1,10):
            p *= 1-F(1,2**(2*k-1))
            self.assertGreater(p,F(1,3))

    def test_sparse(self):
        # Each extra spike is small in sum but charges an entire earlier block.
        required = [F(1,2**(h+1)) for h in range(257)]
        for m in range(1,9):
            required[2**m] = F(1,2**(m+1))
        self.assertLess(sum(required),F(3,2))
        for m in range(1,9):
            block = range(2**(m-1)+1,2**m+1)
            self.assertEqual(sum(max(required[h:]) for h in block),F(1,4))

    def test_increments(self):
        for n in range(6):
            for bill in product(range(5),repeat=n):
                d = max(bill,default=0)
                self.assertEqual(d*d,sum(2*h+1 for h in range(4) if d>h))
                self.assertGreaterEqual(sum(j*j for j in bill),d*d)
                if sum(bill)==d:
                    self.assertLessEqual(sum(j>0 for j in bill),1)

    def test_harmonic(self):
        for h in range(257):
            self.assertGreaterEqual(edge(h,True),F(1,2*(h+1)))
            self.assertLess(edge(h,True),F(1,h+1))
        self.assertLess(edge(2),F(1,6))  # old schedule loses
        for n in range(1,14):
            cost = sum(F(depth(k,True),2**k) for k in range(1,n+1))
            self.assertEqual(cost,F(n,2)-1+F(1,2**n))  # divergent partial sums
        for n in range(10):
            block = range(2**n,2**(n+1))
            self.assertGreaterEqual(sum(F(1,2*j) for j in block),F(1,4))


if __name__ == "__main__":
    unittest.main()
