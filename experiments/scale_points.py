"""A finite search for short rational vectors, using the original 234446 model."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt

from gram_height import P, R, chord_x, height, log_positive
from prepare_walk import plus
from which_ten import det


def points(bound):
    """One point per abscissa x=u/d². Choose 2y+x nonnegative."""
    for d in range(1, isqrt(bound)+1):
        v = d*d
        for u in range(-bound, bound+1):
            if gcd(u, d) != 1:
                continue
            delta = ((4*u - 3*v)*u - 316*v*v)*u + 1156*v**3
            if delta < 0:
                continue
            root = isqrt(delta)
            if root*root == delta:
                x, y = F(u, v), F(root-u*d, 2*d**3)
                assert y*y+x*y == x**3-x*x-79*x+289
                yield x, y


def scan():
    assert log_positive(32*R).hi < 17
    assert 3+F(17, 3) < log_positive(6000).lo
    assert 4*220*6116 > 2312**2 and R == 468892
    return sorted((height(p[0], 4).units(6), p) for p in points(6000))


def first():
    found = scan()
    print("H <= 3/2, naive size <= 6000, four doublings, heights in millionths")
    print("abscissas", len(found))
    for box, (x,y) in found:
        print(x, y, *box)


BASIS = ((6,-1), (4,3), (5,-2), (8,7))
OLD = ((-1,1,0,-1), (0,1,0,1), (1,0,1,0), (-1,-1,0,0))
OTHER = {(7,3): (-1,0,0,-1), (3,7): (1,-1,0,0), (0,17): (0,0,1,1)}


def combination(row, basis=BASIS):
    point = None
    for n, (x,y) in zip(row, basis):
        for _ in range(abs(n)):
            point = plus(point, (x, y if n > 0 else -x-y))
    return point


def gram(basis, depth):
    hs = [height(p[0], depth) for p in basis]
    return [[hs[i] if i == j else
             (height(chord_x(p,q), depth)-hs[i]-hs[j]).scale(F(1,2))
             for j,q in enumerate(basis)] for i,p in enumerate(basis)]


def box_radius(G):
    return max(sum(v.scale(F(s[i]*s[j], 4)).hi
                   for i,row in enumerate(G) for j,v in enumerate(row))
               for s in product((-1,1), repeat=len(G)))


def report():
    candidates = scan()
    assert {p for (lo,_),p in candidates if lo <= 900000} == set(BASIS) | set(OTHER)
    assert {p for (lo,_),p in candidates if lo <= 780000} == set(BASIS)
    assert all(lo > 480000 or p == BASIS[0] for (lo,_),p in candidates)
    G = gram(BASIS, 6)
    assert G[0][0].lo > F(12,25) and G[0][0].hi < F(1,2)
    print("model 234446, origin divisor, H and squared areas in millionths")
    print("candidates through 0.90 by lower endpoint", len(BASIS)+len(OTHER))
    print("Gram at six doublings")
    for row in G:
        print(*(v.units(6) for v in row))
    # For any reduced basis with determinant <= 7/25, the longer vector
    # has squared length <= (4/3)*(7/25)/(12/25) = 7/9 < 0.78.
    assert F(4,3)*F(7,25)/F(12,25) < F(78,100)
    for i,j in combinations(range(4),2):
        D = G[i][i]*G[j][j] - G[i][j]*G[i][j]
        print("square", i+1, j+1, *D.units(6))
        if (i,j) == (0,1):
            assert F(1,4) < D.lo <= D.hi < F(7,25)
        else:
            assert D.lo > F(7,25)
    G8 = gram(BASIS[:2], 8)
    D = G8[0][0]*G8[1][1] - G8[0][1]*G8[0][1]
    print("minimum at eight doublings", *D.units(6))
    print("squared radius upper bound", box_radius(G))
    assert box_radius(G) < F(9,10)
    assert tuple(combination(row) for row in OLD) == P
    assert det(OLD) == -3
    assert combination((-1,-1,0,-2), P) == combination((3,0,0,0))
    for point,row in OTHER.items():
        assert combination(row) == point
        print("also inside", point, row)
    print("original rows", OLD, "determinant", det(OLD))
    print("-P1-P2-2P4 = 3(6,-1)", *combination((3,0,0,0)))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--first", action="store_true")
    first() if parser.parse_args().first else report()
