"""Finite controls for the two Sol readings at dfca24e.

Inputs from Which Ten? §§10–13, including rank and the 2-primary group.
No Selmer enumeration or assumption that K,T generate A(Q) integrally.
"""
from collections import Counter
from itertools import combinations, product
from unittest import TestCase

from one_pair import span
from parents import Slip
from test_back_to_13 import D, local_group, multiple, plus, record, row
from test_cancellation import times_mod
from twist_directions import dot, kernel, rows
import which_ten as w


W = tuple(range(16))
R = span((8, 9))  # labels of K,T in W on 118081
OLD = (5, 19, 13)
FIVE = OLD + (17, 113)


def readings(V, masks):
    return {tuple(dot(v, m) for m in masks) for v in V}


def at17():
    a, _, b = (m for _, m in rows(17))
    return a, b


class Readers(TestCase):
    def test_actual_branches(self):
        # A match at level 2 must have trivial image in Sha[2].
        self.assertEqual(kernel(tuple(map(row, OLD))), R)
        hits = {1: {(0, 0)}}
        for n in range(2, 6):
            f = 2**(n-2)
            hits[n] = {(u,v) for u,v in product(range(4), repeat=2)
                       if f*(u+v)%2 == 0 and f*u%4 == 0
                       and (f*v-4)%min(8, 2**n) == 0}
        self.assertEqual([len(hits[n])*4**n for n in hits], [4,16,128,2048,0])
        for n, children in enumerate((4,8,16,0), 1):
            counts = Counter((2*u%4, 2*v%4) for u,v in hits[n+1])
            self.assertTrue(set(counts) <= hits[n])
            # Every rational adjustment at the parent has four preimages.
            self.assertEqual({4*counts[h] for h in hits[n]}, {children})
            # Check by another route. Moving by an included w in W only
            # changes places whose 2-primary exponent exceeds 2^n.
            masks = [row(p) for p, e in zip(OLD, (1,2,3)) if e > n]
            self.assertEqual(len(kernel(masks)), 16 if n == 4 else children)
        # At 16 all 16 possible changes would be invisible, but there is
        # no first child to change. Counts alone cannot justify uniformity.
        self.assertTrue(hits[4])
        self.assertFalse(hits[5])

    def test_observers_and_dates(self):
        four = at17() + (row(5), row(11))
        self.assertEqual(kernel(four), (0,))
        self.assertEqual(readings(R, at17()), readings(W, at17()))
        self.assertNotEqual(readings(R, four), readings(W, four))
        old = tuple(map(row, OLD))
        self.assertEqual(readings(R, old), readings((0,), old))
        self.assertEqual(kernel(old + at17()), (0,))
        # Rank two, Sha[2^infinity] = C4 x C4. Delay T by one test.
        orders = [4**n * min(2**n,4)**2 for n in range(6)]
        upper = [v//u for u,v in zip(orders,orders[1:])]
        self.assertEqual(upper, [16,16,4,4,4])
        lower = [len(readings(span(basis),four))
                 for basis in ((),(8,),(8,),(8,9),(8,9))]
        self.assertEqual(upper.index(lower[-1])+1, 3)
        self.assertEqual(next(i for i, (x,y) in enumerate(zip(upper,lower),1)
                              if x == y), 4)

    def test_reachable_signs(self):
        # p, t root, b(t), slip coefficients, signed norm, mask (P1 low).
        for p,t,b,uv,n,m in ((17,6,8,(5,-32),136,7),
                             (19,4,6,(3,-66),-152,2),
                             (23,2,7,(-5,6),-184,13),
                             (137,63,83,(3,-48),-548,8)):
            z = Slip(*uv)
            self.assertEqual(z.norm(), n)
            self.assertEqual(abs(n), p*(4 if p == 137 else 8))
            self.assertEqual((z.value(t)%p, w.poly(w.G,t)%p), (0,0))
            self.assertEqual(w.poly(w.B,t)%p, b)
            self.assertEqual(dict(rows(p))[b], m)
            self.assertEqual(w.symbol((4*t-27)*(12*t-35),p), 1)
        self.assertEqual(kernel((7,2,8)), (0,5))
        self.assertEqual(kernel((2,13,8)), (0,5))
        for t,b,mask,reach,beta in ((32,63,12,-1,-1), (43,131,4,-1,1),
                                    (63,83,8,1,-1)):
            self.assertEqual(w.poly(w.G,t)%137, 0)
            self.assertEqual(w.poly(w.B,t)%137, b)
            self.assertEqual(dict(rows(137))[b], mask)
            self.assertEqual(w.symbol((4*t-27)*(12*t-35),137), reach)
            self.assertEqual(w.symbol(w.poly(w.BETA,t),137), beta)
            self.assertEqual(len(kernel((7,2,8,mask))), 1 if reach<0 else 2)

    def test_one_invisible_bit(self):
        C = (7,2,8)
        spaces = {span(b) for k in range(5) for b in combinations(range(1,16),k)}
        self.assertEqual(len(spaces), 67)
        for V in spaces:
            if len(V) not in (1,4,16):
                continue
            size = len(readings(V,C))
            self.assertEqual(len(V), {1:1, 2:4, 4:4, 8:16}[size])
            if size == 4:
                self.assertTrue(all(J == V for J in spaces if set(J) <= set(V)
                                    and len(readings(J,C)) == size))
        self.assertEqual(len(readings(R,C)), 4)
        # On d=1 three witnesses give every visible record, missing P3.
        partial = span((1,2,8))
        self.assertNotIn(4, partial)
        self.assertEqual(readings(partial,C), readings(W,C))

    def test_restore_113(self):
        self.assertEqual(D, 118081)
        groups = [local_group(p) for p in FIVE]
        self.assertEqual(list(map(len,groups)), [10,12,8,24,120])
        K,T = (record(FIVE,i) for i in (8,9))
        def mult(n, r):
            return multiple(FIVE,n,r)
        def add(r,s):
            return plus(FIVE,r,s)
        self.assertEqual(mult(40,K), (None,None,None,(13,5),(74,52)))
        self.assertEqual(mult(40,T), (None,(4,16),None,None,(74,52)))
        self.assertEqual(T[-1], mult(34,K)[-1])
        self.assertEqual(mult(120,K), (None,)*5)
        self.assertEqual(mult(60,T), (None,)*5)
        # K and T separately detect the two coefficients modulo 3.
        for p, pos in ((17,3), (19,1)):
            triples = {times_mod(p,3,x) for x in groups[pos]}
            self.assertEqual(len(triples)*3, len(groups[pos]))
            self.assertEqual((K[pos] in triples, T[pos] in triples),
                             (p == 19, p == 17))
        powers = [mult(i,K)[-1] for i in range(120)]
        self.assertEqual(set(powers), groups[-1])
        self.assertNotIn((74,52), powers[::3])
        self.assertEqual(times_mod(113,3,(74,52)), None)
        P = add(K, mult(48,T))  # K-12T on this product
        self.assertEqual(P[:3], (None,)*3)
        self.assertEqual(P[-1], powers[73])
        self.assertEqual(mult(6,P), (None,None,None,None,(55,106)))
        self.assertEqual({mult(6*i,P)[-1] for i in range(20)}, set(powers[::6]))
        # Enumerate actual joint records. Upper bounds use the rank proof.
        image = {add(r,s) for r in {mult(i,K) for i in range(120)}
                 for s in {mult(i,T) for i in range(60)}}
        self.assertEqual(len(image), 7200)
        self.assertEqual(set(Counter(x[:4] for x in image).values()), {20})
        self.assertEqual({x[-1] for x in image if x[:4] == (None,)*4}, set(powers[::6]))
        self.assertEqual({x[-1] for x in image if x[:3] == (None,)*3}, groups[-1])
        # Zero at the first four primes forces the W-class to be zero.
        self.assertEqual(kernel(tuple(map(row,OLD)) + at17()), (0,))
        odd = powers[::8]
        for n in range(1, 6):
            self.assertEqual({times_mod(113,2**n,x) for x in odd}, set(odd))
        self.assertEqual({powers[(i+j)%120] for i in range(0,120,6)
                          for j in range(0,120,8)}, set(powers[::2]))
