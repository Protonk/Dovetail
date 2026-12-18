"""Stein (1.4.1), fixed before the first enclosure, 18 Dec 2026. No table input."""
from fractions import Fraction as F

from companions import (S, add_terms, ceil, count, exp_poly, fourier, moments,
                        pi_hi, pi_lo, plus, report, rhs, sqrt_box)
from reader import prime

N, M = 234446, 1600
MODEL = (1, -1, 0, -79, 289)
C = (-3, -1264, 18496)  # transformed cubic, for odd primes
BASIS = [(-10, 7), (-9, 19), (-8, 23), (-7, 25)]


def curve():
    a, b, d, e, g = MODEL
    h, j, k = a*a+4*b, a*d+2*e, d*d+4*g
    assert C == (h, 8*j, 16*k)
    delta = -h*h*((h*k-j*j)//4)-8*j**3-27*k*k+9*h*j*k
    assert prime(N//2) and delta == 2*N and h*h-24*j == 3801
    assert all(3801 % p for p in (2, N//2))
    a2 = 2-sum((y*y+x*y-x**3+x*x+79*x-289)%2 == 0
               for x in range(2) for y in range(2))
    assert a2 == -1
    print("model", MODEL, "Δ", delta, "N", N, "a2", a2)
    return a2


def tests(points):
    unseen = set(range(1, 1 << len(points)))
    found = {}
    for p in (5, 11, 13, 17):
        doubles = {plus(z, z, p, C) for x in range(p) for y in range(p)
                   if (y*y-rhs(C,x)) % p == 0 for z in [(x, y)]}
        doubles.add(None)
        for mask in sorted(unseen):
            s = None
            for i, (x,y) in enumerate(points):
                if mask >> i & 1:
                    u, v = 4*x, 4*(2*y+x)
                    assert v*v == rhs(C,u)
                    s = plus(s, (u%p,v%p), p, C)
            if s not in doubles:
                found[mask] = p
                unseen.remove(mask)
    return found


def run():
    a2 = curve()
    assert count(C, 3) == 7  # no rational 2-torsion
    found = tests(BASIS)
    assert len(found) == 15
    assert 3 not in tests([BASIS[0]]+BASIS[:3])  # first two coincide
    print("points", BASIS, "witness primes for masks 1..15", [found[m] for m in range(1,16)])
    c = fourier(C, M, 1, {2: a2})
    assert M < N//2 and c[4] == 1 and c[9] == c[3]**2-3
    rl,rh = sqrt_box(N,N)
    cl,ch = 2*pi_lo/rh, 2*pi_hi/rl
    l,u = exp_poly(ch,9)//1, ceil(exp_poly(cl,8))
    print("q bracket times", S, l, u)
    q = F(u,S)
    tail = 2*F(ceil(q**(M+1)*S), S)/(1-q)
    f = report("f(1)", *add_terms([i*v for i,v in enumerate(c)],l,u),
               tail*(M+1+q/(1-q)))
    assert f[0] > 0 or f[1] < 0  # sign + by Fricke
    lo,hi = report("L/2", *add_terms(c,l,u), tail)
    assert lo < 0 < hi and 2*24*max(-lo,hi) < F(1,100)
    for r,(k,a,b,t) in zip((2,4), moments(c,cl,ch,u,tail,80,2048,64,[2,4])):
        print("cells", k)
        lo,hi = report(f"completed order {r} / (2·{r}!)", a,b,t)
        if r == 2:
            assert lo < 0 < hi  # unresolved
        else:
            assert lo > 0


if __name__ == "__main__":
    run()
