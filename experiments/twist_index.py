"""Cancellation on the twist of §8 of How Deep? All heights use the full x limit.

The global Bezout bound and the height intervals are imported from §§7-8.
The local check is exhaustive. The height inequalities are proved in §45.
"""
from math import gcd, isqrt

D, P = 118081, 117223


def cubic(x):
    return 4*x**3 - 3*x*x - 316*x + 1156


def numerator(x):
    return x**4 + 158*x*x - 2312*x + 7108


def roots(p):
    return [x for x in range(p) if cubic(x) % p == 0]


def ruler_only():
    """Use §7's Gram information and the old height floor, before the equation."""
    # The §7 endpoints are in millionths of the full limiting height.
    assert 24_000_000 < 24_789_799 < 25_240_738 < 26_000_000
    assert 44_386_796 - 24_805_425 - 25_240_738 > -6_000_000
    assert 44_402_422 - 24_789_799 - 25_225_112 < 6_000_000
    directions = [(1, 0), (0, 1), (1, 1), (1, -1),
                  (1, 2), (1, -2), (2, 1), (2, -1)]
    covered = {((i*t) % 7, (j*t) % 7)
               for i, j in directions for t in range(1, 7)}
    assert len(covered) == 48 and (0, 0) not in covered
    assert all(29*(i*i+j*j)*100 < 367*49 for i, j in directions)
    # Index two is compatible with the weaker information. Halving K
    # leaves the minimum above 3.67, since Q >= 1/4 off the origin.
    assert 21*100 > 4*367
    return [(i, m) for i in (1, 3, 5) for m in range(2, 31, 2)
            if 13*i*i <= m*m <= 19*i*i]


def check():
    for p in (P, D):
        assert all(p % i for i in range(2, isqrt(p)+1))
    assert roots(D) == []
    a, b = roots(P)
    assert (a, b) == (7592, 72734)
    assert numerator(a) % P == 0 and numerator(b) % P == 9272
    assert (12*a*a - 6*a - 316) % P == 0
    assert cubic(a)//P % P == 43107
    assert gcd(numerator(a), cubic(a)) == 4*P == 468892
    # Identity of quartics by evaluation at five different points.
    for x in range(5):
        assert 32*220*numerator(x) == (220*(x**4+31*(x*x-32)**2)
                                       + 32*((220*x-1156)**2+9184))
    assert 9184 > 41*220 and 41**3 > 128*4**3 and 11**45 < 4**45*D**4
    assert 4*619*16 < 9*3*45**2 and 44402422 < 45000000
    assert ruler_only() == [(1, 4), (3, 12), (5, 20)]
    print("Ruler alone excludes 7. With receipt 2, date 8.")
    print(f"No root mod {D}. Roots mod {P}: {a}, {b}. Only {a} cancels.")
    print("Cubic at double root divided by p, mod p:", cubic(a)//P % P)
    print("Without the equation, gcd at (7592,1):", gcd(numerator(a), cubic(a)))
    print("With the equation: g divides 4. Full height > 45/4. Index in saturation 1.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
