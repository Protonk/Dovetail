"""Finite checks for reports/fable-04. Use §3's class group and half-ideals."""
from itertools import product
from pathlib import Path
from unittest import TestCase

from one_pair import U, V, factors, local, span
from parent_character import mul
import which_ten as w


FIRST = Path(__file__).resolve().parents[1] / "reports/fable-04/first-run.txt"
GROUP = tuple(product(range(4), range(2)))  # lambda, lambda/mu


def divisible_by(n):
    # (alpha)=a^2. Can one change alpha by a square to get (alpha')=b^n?
    powers = {(n//2*i % 4, n//2*j % 2) for i,j in GROUP}
    return {x for x in range(16) if (2*((x>>2)&1), x>>3) in powers}


class FourthIdeal(TestCase):
    def test_representative(self):
        numerator = mul((-1,-6,82), (-1,-6,78), *((1,-3),)*4)
        denominator = mul((4,), (1,1), (1,1), (1,-4), (1,-4))
        q = (9,-86,174)
        self.assertTrue(any(denominator))
        self.assertEqual(numerator, mul(q,denominator))
        self.assertEqual(w.resultant(w.G,q), 16)
        self.assertEqual([w.poly(q,r)%2 for r in (0,1)], [0,1])
        # Same absolute norm alone need not give the same ideal.
        other = mul((1,-3),(1,-3))
        self.assertEqual(w.resultant(w.G,other), 16)
        self.assertEqual([w.poly(other,r)%2 for r in (0,1)], [1,0])
        self.assertEqual(FIRST.read_text().splitlines()[0],
                         f"V: numerator {numerator} denominator {denominator} "
                         f"quotient {q} norm 16 residues 2 0 1")

    def test_kernel(self):
        kernel = {i for i in range(16) if not any(local(i,17))}
        self.assertEqual(kernel, {0,U,V,U^V})
        for n,total,inside in [(2,16,kernel),(4,8,{0,V}),(8,4,{0})]:
            self.assertEqual(len(divisible_by(n)), total)
            self.assertEqual(divisible_by(n) & kernel, inside)
        self.assertEqual({i for i in kernel if local(i,11)==(0,)}, {0,U^V})
        lines = FIRST.read_text().splitlines()
        for i in range(16):
            a,_,b = local(i,17)
            c,e,g = (local(i,p)[0] for p in (5,11,227))
            fails = int(i not in divisible_by(4))
            self.assertEqual(fails, b^c)
            self.assertEqual(g, fails)
            self.assertEqual(lines[1+i], f"{i} {a}{b} {c} {e} {g} {fails}")

    def test_five_possible_images(self):
        # Both twists exhibit 8 and 9. Class 8 itself fails the raw ideal test.
        self.assertNotIn(8, divisible_by(4))
        self.assertEqual(local(8,5), (0,))
        for extra in [(), (V,), (U,), (U^V,), (U,V)]:
            image = set(span((8,9)+extra))
            kernel = image & {0,U,V,U^V}
            holds = all(local(i,5)==(0,) for i in image)
            self.assertEqual(holds, kernel <= divisible_by(4))
            self.assertEqual(holds, extra in [(), (V,)])

    def test_bad_prime(self):
        lines = FIRST.read_text().splitlines()[17:]
        inputs = (1281,201,1561,3049,118081,132697,341929,17,41,73)
        self.assertEqual(len(inputs),len(lines))
        for d,line in zip(inputs,lines):
            primes = factors(d)
            roots = [sum(w.poly(w.H,x)%p == 0 for x in range(p)) for p in primes]
            value = w.symbol(d,117223)
            self.assertEqual(line, f"{d} {primes} {value} {roots}")
            self.assertEqual(d%8,1)
            if d==73:
                self.assertEqual((roots,value), ([1],-1))
            else:
                self.assertEqual(value,1)
                self.assertEqual(roots, [3] if d==17 else [0]*len(primes))
