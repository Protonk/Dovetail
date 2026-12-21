"""Can the proposed generators account for the gap? See reports/fable-07.

Use the x-height (twice the convention of gram_height), all real components,
and the two indicated finite Tamagawa products. No leading coefficient enters
the calculation. All bounds use rational endpoints.
"""
from fractions import Fraction as F
from math import isqrt

import gram_height as gh
from companions import pi_hi, pi_lo
from gram_height import Interval, log_positive
from interchange import TWIST, Reduction, witnesses
from small import rhs
from which_ten import poly


def on389(x, y):
    return y*y + y == rhs(1, -2, x)


def add389(p, q):
    """Chord or tangent on y²+y=x³+x²-2x for the affine sums below."""
    x, y = p
    u, v = q
    assert on389(x, y) and on389(u, v)
    m = F(3*x*x + 2*x - 2, 2*y+1) if p == q else F(v-y, u-x)
    z = m*m - 1 - x - u
    result = z, m*(x-z) - y - 1
    assert on389(*result)
    return result


P, Q = (0, 0), (1, 0)
NUM = (1, 0, 4, -2, 3)
DEN = (0, 4, 4, -8, 1)


def height389(x, steps=6):
    """The bound log(1728)<8 is checked by small_points()."""
    for _ in range(steps):
        x = F(poly(NUM, x), poly(DEN, x))
    size = max(abs(x.numerator), x.denominator)
    tail = F(8, 3*4**steps)
    approx = log_positive(size).scale(F(1, 4**steps))
    return approx + Interval(-tail, tail)


def small_points():
    """All rational abscissas on 389a1 of primitive size at most 20."""
    _, rows = gh.certificate(NUM, DEN)
    assert max(sum(map(abs, r)) for r in (NUM, DEN, *rows)) == 1728
    assert log_positive(1728).hi < 8 and log_positive(21).lo > 3
    found = set()
    for u in range(-20, 21):
        for v in range(1, 21):
            x = F(u, v)
            s = poly(DEN, x)
            if s >= 0 and all(isqrt(n)**2 == n for n in (s.numerator, s.denominator)):
                assert height389(x, 3).lo > F(1, 4)
                found.add(x)
    return sorted(found)


def twist_heights():
    """Transfer X' to X'/(4d) on the original x-line before doubling."""
    d = TWIST
    (x, y), (u, v) = [(F(a, c*c), F(b, c**3)) for a, b, c in witnesses(d)]
    slope = (y-v)/(x-u)
    z = slope*slope + 3*d - x - u
    for a, b in ((x, y), (u, v), (z, slope*(x-z)-y)):
        assert b*b == a**3 - 3*d*a*a - 1264*d*d*a + 18496*d**3
        yield gh.height(a/(4*d), 5).scale(2)


def determinant(a, b, c):
    """Heights of the two points and their sum, in that order."""
    off = (c - a - b).scale(F(1, 2))
    return a*b - off*off


def root(cubic, lo, hi):
    assert poly(cubic, lo)*poly(cubic, hi) < 0
    for _ in range(40):
        mid = F(lo+hi, 2)
        if poly(cubic, lo)*poly(cubic, mid) <= 0:
            hi = mid
        else:
            lo = mid
    return Interval(lo, hi)


def sqrt(a):
    scale = 10**14
    return Interval(F(isqrt(int(a.lo*scale**2)), scale),
                    F(isqrt(int(a.hi*scale**2))+1, scale))


def period(cubic, brackets, d=1):
    """Two real components. Trap the AGM between its successive means."""
    x, y, z = [root(cubic, *b) for b in brackets]
    a, b = sqrt((z-x).scale(d)), sqrt((z-y).scale(d))
    for _ in range(6):
        a, b = (a+b).scale(F(1, 2)), sqrt(a*b)
    return Interval(2*pi_lo, 2*pi_hi).over(Interval(b.lo, a.hi))


def lines(ell, p):
    """Surviving projective coefficient pairs of ell-divisible combinations."""
    r = Reduction(p)
    assert r.n % ell == 0
    a, b = (r.mul(r.n//ell, pt) for pt in (r.U, r.V))
    pairs = [(1, j) for j in range(ell)] + [(0, 1)]
    return {(i, j) for i, j in pairs if r.add(r.mul(i, a), r.mul(j, b)) is None}


def report():
    print("389 finite x of size <= 20", *small_points())
    h = [height389(x) for x, _ in (P, Q, add389(P, Q))]
    w = period(DEN, [(-3, -2), (0, F(1, 2)), (F(1, 2), 1)])
    k = list(twist_heights())
    v = period(gh.DEN, [(-11, -10), (5, F(11, 2)), (F(11, 2), 6)], TWIST)
    print("Outward endpoints in millionths. Natural x-heights, full periods.")
    for name, triple, omega, tam, change in (
            ("389", h, w, 1, 3), ("118081", k, v, 2, 4)):
        det = determinant(*triple)
        product = (det*omega).scale(tam)
        print(name, "heights of first, second, sum", *(a.units(6) for a in triple))
        print("det", det.units(6), "period", omega.units(6), "finite factor", tam)
        print("product", product.units(6), "after multiplying the second point by",
              change, product.scale(change**2).units(6))
    for ell, primes in ((3, (17, 19)), (5, (5, 43)), (7, (3, 47))):
        for p in primes:
            print("ell", ell, "p", p, "survivors", sorted(lines(ell, p)))


if __name__ == "__main__":
    report()
