"""Exact checks on Stein's Euler data and two finite lists of local replies."""
from math import gcd, isqrt, prod

from four import C, N, count
from reader import prime

BAD = (2, 117223)
BASE = {2, 3, 5, 11, 13, 17, 117223}
# (p, U, V) for U = 4x, V = 4(2y+x).
TARGET = ((13, -32, 152), (17, -40, 16))


def no_line(p, ell):
    """A Frobenius with no eigenvalue over F_ell precludes an invariant line."""
    assert p != ell and N % p
    trace = p + 1 - count(C, p)
    return all((x*x - trace*x + p) % ell for x in range(ell))


def cutoff():
    assert N == prod(BAD) and prime(BAD[1])
    index = prod(p+1 for p in BAD)
    return 2*index // (12 * 2**len(BAD))


def twist(primes):
    places = set(primes) | BASE
    assert all(p == 2 or prime(p) for p in places)
    m = 8 * prod(places - {2, 13, 17})
    k = next(i for i in range(40, 40+13*17)
             if all((1+(i-u)*m*m) % p == 0 for p,u,_ in TARGET))
    j = next(i for i in range(13*17)
             if all(((1+i*m)*pow(m,3,p)*v-1) % p == 0 for p,_,v in TARGET))
    a = 1 + k*m*m
    b = 1 + j*m
    s = m*m
    f = ((a-3*s)*a-1264*s*s)*a + 18496*s**3
    d = b*b*f
    # The new integral model has coefficients 1,(-3d-1)/4,0,-79d^2,289d^3.
    assert (d-1) % (13*17*m) == 0
    assert d > 0 and isqrt(d)**2 != d
    # Clear denominators in the transformed cubic, X = u/m^2, Y = v/m^3.
    u, v = d*a, d*b*f
    h = d*s
    assert v*v == ((u-3*h)*u-1264*h*h)*u + 18496*h**3
    assert gcd(u, m) == 1  # pole of X at 5 and 11
    row = [None, None]
    for p,_,_ in TARGET:
        x4 = u*pow(m,-2,p) % p
        y8 = (v*pow(m,-3,p)-x4) % p
        row.append((x4*pow(4,-1,p) % p, y8*pow(8,-1,p) % p))
    assert row == [None, None, (5,10), (7,7)]
    return m, k, j, d, row


def run():
    for p in (3, 5):
        ells = [ell for ell in (2, 3, 5, 7) if p != ell and no_line(p, ell)]
        print("p", p, "trace", p+1-count(C,p), "no line for", ells)
    limit = cutoff()
    print("weight 2 level", N, "bad factors fixed", BAD, "prime bound", limit)
    larger = BASE | {p for p in range(3, limit+1, 2) if prime(p)}
    for places in (BASE, larger):
        m,k,j,d,row = twist(places)
        print("places", len(places), "k", k, "j", j, "D bits", d.bit_length())
        if places == BASE:
            print("m", m, "D", d)
        print("D positive nonsquare, local squares, row at 5 11 13 17", row)


if __name__ == "__main__":
    run()
