"""Choose points from the sum and product of the two residual zeros.
Frozen test in reports/split/before.md. Only the two specified models.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, gcd, isqrt

from gram_height import Interval, certificate, log_positive

MODELS = {53771: (0, -30, 41), 234446: (-1, -79, 289)}
BOX = {53771: (F(123, 100)**2, F(124, 100)**2),
       234446: (-F(1, 900000000), F(1, 900000000))}
X = {53771: (F(29996, 10000), F(29997, 10000)),
     234446: (F(-3655355748, 10**280), F(3655355747, 10**280))}


def candidates(model, bound=100):
    """Increasing abscissas. The square root fixes the representative."""
    a, b, c = model
    points = []
    for d in range(1, isqrt(bound)+1):
        v = d*d
        for r in range(-bound, bound+1):
            if gcd(r, d) != 1:
                continue
            delta = 4*r**3 + (1+4*a)*r*r*v + 4*b*r*v*v + 4*c*v**3
            if delta < 0 or isqrt(delta)**2 != delta:
                continue
            x, y = F(r, v), F(isqrt(delta)-r*d, 2*d**3)
            assert y*y+x*y == x**3+a*x*x+b*x+c and 2*y+x >= 0
            points.append((x, y))
    return sorted(points)


def choose(points, lo, hi):
    """Check one closed enclosure. Return the winner and its full cell (l,r]."""
    if not points or lo > hi:
        raise ValueError("empty search")
    def winner(t):
        return min(points, key=lambda p: (abs(p[0]-t), p[0]))
    p = winner(lo)
    if winner(hi) != p:
        raise ValueError("unresolved nearest point")
    i = points.index(p)
    l = (points[i-1][0]+p[0])/2 if i else None
    r = (points[i+1][0]+p[0])/2 if i+1 < len(points) else None
    return p, l, r


@lru_cache(None)
def duplication(model):
    a, b, c = model
    t = 1+4*a
    f = (1, 0, -2*b, -8*c, b*b-t*c)
    g = (0, 4, t, 4*b, 4*c)
    R, rows = certificate(f, g)
    C = max(sum(map(abs, row)) for row in (f, g, *rows))
    return f, g, R, ceil(log_positive(C).hi)


@lru_cache(None)
def height(model, x, depth=6):
    f, g, R, K = duplication(model)
    u, v = x.numerator, x.denominator
    for _ in range(depth):
        terms = u**4, u**3*v, (u*v)**2, u*v**3, v**4
        r, s = (sum(a*b for a, b in zip(row, terms)) for row in (f, g))
        d = gcd(r, s)
        assert R % d == 0
        if s < 0:
            d = -d
        u, v = r//d, s//d
    center = log_positive(max(abs(u), v)).scale(F(1, 2*4**depth))
    tail = F(K, 6*4**depth)
    l, r = (center + Interval(-tail, tail)).units(12)
    return Interval(F(l, 10**12), F(r, 10**12))


def chord(model, p, q):
    x, y = p
    u, v = q
    m = (v-y)/(u-x)
    r = m*m+m-model[0]-x-u
    s = -r-y-m*(r-x)
    a, b, c = model
    assert s*s+r*s == r**3+a*r*r+b*r+c
    return r, s


def measure(model, p, q):
    if p[0] == q[0]:
        return Interval(F(0), F(0))
    a, b = (height(model, x) for x in (p[0], q[0]))
    c = (height(model, chord(model, p, q)[0])-a-b).scale(F(1, 2))
    return a*b-c*c


def price(det, lo, hi):
    if det.hi <= 0:
        return "dependent"
    if det.lo > max(lo**2, hi**2):
        return "too dear"
    if det.lo > 0 and lo*hi > 0 and det.hi <= min(lo**2, hi**2):
        return "paid"
    return "unresolved"


def run(n):
    model = MODELS[n]
    points = candidates(model)
    print(n, "model", model, "duplication f,g,R,K", duplication(model))
    print("points", " ".join(f"({x},{y})" for x, y in points))
    p, _, _ = choose(points, 0, 0)
    print("first", *p)
    for label, box in [("disc", BOX[n]), ("erased", (0, 0))]:
        for omit in (False, True):
            q, l, r = choose([t for t in points if not omit or t != p], *box)
            det = measure(model, p, q)
            print(label, "omit", int(omit), "second", *q, "cell", l, r,
                  "D in millionths", *det.units(6), price(det, *X[n]))
            if p != q:
                S = chord(model, p, q)
                T = chord(model, p, (q[0], -q[0]-q[1]))
                print("S", *S, "T", *T, "full D in millionths", *det.scale(16).units(6))


if __name__ == "__main__":
    for number in MODELS:
        run(number)
