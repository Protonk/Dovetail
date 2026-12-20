"""Finite additions for the proposed change to Which Ten?, pp.40–41.

Inputs are the signed maps and primed coordinates on d=118081. The tests
make no inference from agreement of local images to equality in Selmer.
"""
from itertools import product
from unittest import TestCase

from test_back_to_13 import D, L, local_group, on_cover, row
from test_cancellation import add_mod, times_mod
from test_keep47 import reduction
from twist_directions import dot


def difference(p, A, B):
    return add_mod(p, A, (B[0], -B[1] % p))


class Continuing(TestCase):
    def test_identify_the_match(self):
        # A count of one does not identify which coset was read.
        self.assertEqual(D, 118081)
        R = (10, 3)
        points = [times_mod(13, i, R) for i in range(8)]
        self.assertEqual(set(points), local_group(13))
        self.assertEqual(points[::4], [None, (4, 0)])
        self.assertEqual(points[2::4], [(3, 11), (3, 2)])
        def through_four(target):
            return {(u,v) for u,v in product(range(4), repeat=2)
                    if u == 0 and v%2 == 0 and target in points[v::4]}
        def through_eight(target):
            return {(u,v) for u,v in product(range(4), repeat=2)
                    if 2*u%4 == 0 and points[2*v] == target}
        for target, v, v2 in (((4,0),0,2), ((3,11),2,1), ((3,2),2,3)):
            old, new = through_four(target), through_eight(target)
            self.assertEqual(old, {(0,v)})
            self.assertEqual(new, {(0,v2), (2,v2)})
            self.assertEqual({(2*a%4,2*b%4) for a,b in new}, old)
            self.assertTrue(old.isdisjoint(new))

    def test_the_three_places_and_two_more(self):
        # Read a coset modulo 8 or 16 by multiplying by the odd part m.
        # Recompute A and B on the covers, rather than assuming the table.
        cases = (
            (13,1, (1,0,8,11), (1,5,7,9), (3,11), (3,2), (4,0), (4,0)),
            (47,7, (1,0,38,11), (1,0,0,11), (42,15), (42,32), (39,0), (39,0)),
            (113,15, (1,1,46,108), (1,0,88,107), (44,15), (44,15), None, (70,0)),
        )
        for p,m,v,w,x,y,delta,endpoint in cases:
            with self.subTest(p=p):
                G = local_group(p)
                self.assertEqual(len(G),8*m)
                self.assertEqual({P for P in G if times_mod(p,m,P) is None},
                                 {times_mod(p,8,P) for P in G})
                A = on_cover(p,0,v)[0]
                B = on_cover(p,1,w)[0]
                K = reduction(D,8,p)
                X = times_mod(p,2*m,A)
                Y = times_mod(p,2*m,B)
                self.assertEqual((X,Y),(x,y))
                self.assertEqual(difference(p,Y,X),delta)
                self.assertIsNone(times_mod(p,2,delta))
                self.assertEqual(times_mod(p,2,X),endpoint)
                self.assertEqual(times_mod(p,4*m,add_mod(p,A,K)),delta)
        for p in (5,19):
            G = local_group(p)
            self.assertEqual({times_mod(p,4,P) for P in G},
                             {times_mod(p,8,P) for P in G})

    def test_a_rational_adjustment(self):
        # Under projection the labels are L, L+P4 and P2+L.
        # Their readings at 47 and 113 do not separate the last two.
        def bits(w):
            return tuple(dot(w,row(p)) for p in (13,47,113))
        self.assertEqual(bits(L),(1,1,1))
        self.assertEqual(bits(L^8),bits(L^2))
        self.assertEqual(bits(L^2),(1,1,0))
        self.assertEqual(dot(2^8,row(19)),1)
        self.assertEqual({dot(x,row(19)) for x in (0,1,8,9)}, {0})
        self.assertEqual(dot(L,row(19)),0)
