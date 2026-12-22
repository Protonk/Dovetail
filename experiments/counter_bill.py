"""Replay the exchange at the counter on y²+xy=x³-x²-79x+289.

In this computation H is half the limiting log x-height. The actual
comparison is invariant under a common positive change of ruler.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations

from gram_height import K, R, height, log_positive
from scale_points import BASIS, OLD, P, combination, gram, points

LIMIT = 1350
S = combination((1, 1, 0, 0))
U = combination((0, 0, 1, 1))


def square(p, q, depth):
    g = gram((p, q), depth)
    return g[0][0]*g[1][1] - g[0][1]*g[0][1]


def survey():
    """Original screen against the old group. The subsequent proof omits W."""
    print("S=", S, "U=", U, "old points", P)
    for v in (U, *P[:3]):
        d = square(S, v, 6)
        print("V=", v, "D(S,V) in millionths", d.units(6))
        print("A<2W", d.hi < 4*F(277508, 10**6), "A<3W", d.hi < 9*F(277508, 10**6))
    print("direct group check")
    row = (0, 1, 1, 1)
    assert combination(row, P) == U
    print("coordinates on old list", row)


def box():
    # H >= log M / 2 - 17/6 and H <= .77 imply M < LIMIT.
    assert K == 24 and R == 468892 and log_positive(32*R).hi < 17
    assert F(154, 100) + F(17, 3) < log_positive(LIMIT).lo
    found = sorted((height(p[0], 4).units(6), p) for p in points(LIMIT))
    assert len(found) == 108
    assert found[0][0][0] > 470000
    assert tuple(p for (lo, _), p in found if lo <= 770000) == BASIS
    return found


def comparison(depth):
    receipt = square(S, U, depth)
    pairs = [square(p, q, depth).scale(4) for p, q in combinations(BASIS, 2)]
    return receipt, pairs


def report():
    assert S == (-7, -18) == combination((0, 0, 0, -1), P)
    assert U == (0, 17) == combination((0, 1, 1, 1), P)
    assert tuple(combination(row) for row in OLD) == P
    found = box()
    print("Box size", LIMIT, "candidates", len(found), "first five (H in millionths)")
    for (a, b), (x, y) in found[:5]:
        print(x, y, a, b)
    for n in (4, 5, 6):
        d, costs = comparison(n)
        lower = [c.units(6)[0] for c in costs]
        print("doublings", n, "D(S,U)", d.units(6), "4D lower bounds", lower)
        if n == 5:
            # If the second reduced length squared reaches .77,
            # 4D >= 3ab > 3(.47)(.77). Otherwise use the six pairs.
            assert 0 < d.lo and d.units(6)[1] <= 1082768
            assert 3*470000*770000 > 1082768*10**6
            assert min(lower) >= 1088639 > 1082768
    print("All six reduced pairs exclude a match. Controls passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--survey", action="store_true", help="replay the exploratory comparison")
    group.add_argument("--box", action="store_true", help="list all candidates with H in millionths")
    args = parser.parse_args()
    if args.survey:
        survey()
    elif args.box:
        for (a, b), (x, y) in box():
            print(x, y, a, b)
    else:
        report()
