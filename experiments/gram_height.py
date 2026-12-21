"""Gram enclosures for three points on the original model of 234446.a1.

Only the quartics and the chord formula depend on the equation. No floating
point logarithms. See teaching/third.md for the normalization and tail.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, floor, gcd, lcm
from which_ten import P, det


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __post_init__(self):
        if self.hi < self.lo:
            raise ValueError("reversed endpoints")

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other):
        products = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    def scale(self, factor):
        a, b = factor*self.lo, factor*self.hi
        return Interval(min(a,b), max(a,b))

    def over(self, positive):
        if positive.lo <= 0:
            raise ValueError("need a positive denominator")
        return self * Interval(F(1, positive.hi), F(1, positive.lo))

    def units(self, digits):
        return floor(self.lo * 10**digits), ceil(self.hi * 10**digits)


def log_mantissa(x, terms=18):
    """On [1,2] the omitted part of 2 atanh(z) is at most a geometric tail."""
    if not 1 <= x <= 2 or terms < 1:
        raise ValueError("log_mantissa domain")
    z = F(x-1, x+1)
    s = sum(2*z**i/i for i in range(1, 2*terms, 2))
    j = 2*terms+1
    return Interval(s, s + 2*z**j/(j*(1-z*z)))


LOG2 = log_mantissa(2)


def log_positive(h, *, bits=64, terms=18):
    if h < 1 or bits < 1 or terms < 1:
        raise ValueError("positive integer, precision and series length required")
    d = h.bit_length()-1
    # Bracket h/2^d by adjacent dyadics.
    cut = max(d+1-bits, 0)
    unit = 1 << (d-cut)
    m = h >> cut
    lo = log_mantissa(F(m,unit), terms).lo
    hi = log_mantissa(F(m + int((m << cut) < h),unit), terms).hi
    log2 = LOG2 if terms == 18 else log_mantissa(2, terms)
    return log2.scale(d) + Interval(lo,hi)


# Coefficients in descending powers of u, homogenized to degree four.
NUM = (1, 0, 158, -2312, 7108)
DEN = (0, 4, -3, -316, 1156)


def certificate(f, g):
    """Integral combinations for R u^7, R v^7. Return R and both rows."""
    rows = [(0,)*i + q + (0,)*(3-i) for q in (f,g) for i in range(4)]
    d = det(rows)
    if not d:
        raise ValueError("common projective root")

    def coefficients(j):
        def cofactor(i):
            minor = [r[:j]+r[j+1:] for r in rows[:i]+rows[i+1:]]
            return (-1)**(i+j)*det(minor)
        return [F(cofactor(i),d) for i in range(8)]

    rational = [coefficients(j) for j in (0,7)]
    R = lcm(*(x.denominator for row in rational for x in row))
    full = [tuple(int(x*R) for x in row) for row in rational]
    for j, a in zip((0,7), full):
        assert [sum(c*r[i] for c,r in zip(a,rows)) for i in range(8)] == [
            R*int(i == j) for i in range(8)]
    return R, full


R, ROWS = certificate(NUM, DEN)
C = max(sum(map(abs,row)) for row in (NUM,DEN,*ROWS))
K = ceil(log_positive(C).hi)


def twice(u,v):
    """Primitive projective x-coordinate of the double, including infinity."""
    powers = (u**4, u**3*v, (u*v)**2, u*v**3, v**4)
    a,b = (sum(c*t for c,t in zip(row,powers)) for row in (NUM,DEN))
    d = gcd(a,b)
    assert R % d == 0
    if b < 0:
        d = -d
    return a//d, b//d


def chord_x(left, right):
    x,y = left
    u,v = right
    slope = F(v-y,u-x)
    return slope*(slope+1)+1-x-u


@lru_cache(None)
def coordinate(x,m):
    if m < 0:
        raise ValueError("negative stage")
    if m == 0:
        return x.numerator, x.denominator
    return twice(*coordinate(x,m-1))


def height(x, m, *, bits=64, terms=18, digits=12):
    """Enclose the height of the origin divisor. Round out before polarization."""
    u,v = coordinate(x,m)
    approx = log_positive(max(abs(u), v), bits=bits, terms=terms).scale(F(1,2*4**m))
    error = F(K,6*4**m)
    a,b = (approx + Interval(-error,error)).units(digits)
    return Interval(F(a,10**digits), F(b,10**digits))


@dataclass(frozen=True)
class Gram:
    # Symmetric rows (a,b,c), (b,d,e), (c,e,f).
    a: Interval
    b: Interval
    c: Interval
    d: Interval
    e: Interval
    f: Interval

    def plane(self):
        return self.a*self.d - self.b*self.b

    def volume2(self):
        return (self.plane()*self.f + (self.b*self.c*self.e).scale(2)
                - self.a*self.e*self.e - self.d*self.c*self.c)

    def normal2(self):
        return self.volume2().over(self.plane())


@lru_cache(None)
def enclose(m, points=(P[0], P[1], P[3])):
    """Three affine points with distinct abscissae, in the given order."""
    for x,y in points:
        if y*y + x*y != x**3 - x*x - 79*x + 289:
            raise ValueError("point off the fixed curve")
    a,d,f = (height(x,m) for x,_ in points)

    def dot(i,j,x,y):
        return (height(chord_x(points[i],points[j]),m) - x - y).scale(F(1,2))

    return Gram(a, dot(0,1,a,d), dot(0,2,a,f), d, dot(1,2,d,f), f)
