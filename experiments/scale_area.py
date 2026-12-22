"""Unsigned areas on Stein. See reports/scale/area.md for the proof and tails."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial

from companions import fourier
from four import N, C
from gram_height import Interval
from machine import strip
from strip import S, exp_box, initial, multiply, up

U = 10**28
TERMS = 256
PANELS = 128
DEGREE = 12


def weights(n):
    """Integrate the Lagrange polynomials on [0,1] with nodes i/n."""
    values = []
    for i in range(n+1):
        poly = [F(1)]
        for j in range(n+1):
            if j != i:
                poly = [(n*a-j*b)/(i-j) for a,b in zip([F(0)]+poly, poly+[F(0)])]
        values.append(sum(c/(k+1) for k,c in enumerate(poly)))
    for k in range(n+1):
        assert sum(w*F(i,n)**k for i,w in enumerate(values)) == F(1,k+1)
    return values


def primitive():
    c = initial(N)
    coeffs = fourier(C, TERMS, 1, {2: -1})
    assert coeffs[1] == 1 and coeffs[5] == -4
    tail = 10*F(4,5)**(TERMS+1)
    terms = [(a*U//n, up(a*U,n)) for n,a in enumerate(coeffs) if n][::-1]

    @lru_cache(None)
    def value(v):
        assert 3 <= v <= 9
        t = multiply(c, exp_box(v.numerator*S//v.denominator, up(v.numerator*S, v.denominator)))
        a,b = exp_box(*t)
        l,h = S*U//b, up(S*U,a)
        assert 0 <= l <= h and 5*h <= 4*U
        lo = hi = 0
        for left,right in terms:
            lo += left
            hi += right
            lo = lo*(h if lo < 0 else l)//U
            hi = up(hi*(h if hi >= 0 else l),U)
        return Interval(F(lo,U)-tail, F(hi,U)+tail)
    return value


def crossing(P):
    left,right = F(3), F(4)
    assert P(left).hi < 0 < P(right).lo
    for _ in range(60):
        v = (left+right)/2
        pv = P(v)
        if pv.hi < 0:
            left = v
        elif pv.lo > 0:
            right = v
        else:
            raise ArithmeticError("crossing unresolved")
    return left,right


def exp_lower(y):
    return sum(F(y)**k/factorial(k) for k in range(24))


def measure():
    P = primitive()
    l,r = crossing(P)
    print("Stein 234446, sign +1, x = L''(1)/4, crossing bracket", l, r)
    # On every complex half-unit disc |v P(v)| < 160.
    assert exp_lower(F(5,2))*F(7,8)/78 > F(1,8)
    w = weights(DEGREE)
    width = (9-r)/PANELS
    mass = sum(map(abs,w))
    total = Interval(F(0), F(0))
    for i in range(PANELS):
        for j,weight in enumerate(w):
            v = r+width*(i+F(j,DEGREE))
            total = total+P(v).scale(weight*width*v)
    # Taylor remainder on a panel, charged to integral and rule.
    error = (9-r)*(1+mass)*160*width**(DEGREE+1)/(1-width)
    assert exp_lower(9) > 7800 and exp_lower(5) > 100
    # Missed piece by the crossing and tail past 9 are positive.
    missed = 160*(r-l) + F(40,10**40)
    positive = total + Interval(-error, error+missed)
    rows = strip("234446")["rows"]
    assert rows[0] == [10**280,-1503655355748,0]
    x = F(-rows[0][1], rows[0][0])
    negative = positive + Interval(-x,x)
    print("panels", PANELS, "degree", DEGREE, "sum absolute weights", mass)
    print("Fourier terms", TERMS, "fixed-point denominator", U)
    print("in units 1e-15 after Fourier tails and rounding", *total.units(15))
    print("panel error and two missed pieces, upper", Interval(error,error+missed).units(15)[1])
    print("positive area in units 1e-15", *positive.units(15))
    print("negative area in units 1e-15", *negative.units(15))
    return positive,negative


if __name__ == "__main__":
    measure()
