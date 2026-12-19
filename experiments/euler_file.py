"""Exact checks on Stein's Euler data and two finite lists of local replies."""
from math import gcd, isqrt, prod

from four import C, N, count, rhs
from reader import prime

BAD = (2, 117223)
BASE = {2, 3, 5, 11, 13, 17, 117223}
TARGET = ((5, 10), (7, 7))


def no_line(p, ell):
    """A Frobenius with no eigenvalue over F_ell precludes an invariant line."""
    assert p != ell and N % p
    trace = p + 1 - count(C, p)
    return all((x*x - trace*x + p) % ell for x in range(ell))


def cutoff():
    assert N == prod(BAD) and prime(BAD[1])
    index = prod(p+1 for p in BAD)
    return 2*index // (12 * 2**len(BAD))


def large_list():
    return BASE | {p for p in range(3, cutoff()+1, 2) if prime(p)}


def reference():
    """Return all required a_p, including the two multiplicative factors."""
    traces = {p:p+1-count(C, p) for p in sorted(large_list()) if p != 2}
    # Count the affine solutions on the original model at two.
    traces[2] = 2 - sum((y*y+x*y-x**3+x*x+79*x-289) % 2 == 0
                        for x in range(2) for y in range(2))
    return traces


def matches(conductor, traces, expected):
    """Sufficient identification test on genuine curve data. False leaves it open."""
    return conductor == N and all(traces.get(p) == a for p,a in expected.items())


def transformed(p, point):
    x, y = point
    u, v = 4*x % p, 4*(2*y+x) % p
    if (v*v-rhs(C, u)) % p:
        raise ValueError("target is off the reduced curve")
    return u, v


def twist(primes, target=TARGET):
    """Prescribe one point at 13 and one at 17, with poles at 5 and 11."""
    places = set(primes) | BASE
    assert all(p == 2 or prime(p) for p in places)
    assert len(target) == 2
    affine = {p:transformed(p, t) for p,t in zip((13,17), target) if t is not None}
    m = 8 * prod(places - {2} - set(affine))
    c = prod(p for p,(_,v) in affine.items() if v == 0)
    ks, js = {}, {}
    for p,(u,v) in affine.items():
        if v:
            ks[p] = (u - pow(m,-2,p)) % p
            residue = c*pow(v,-1,p)
        else:
            # Simple root of the cubic. Lift so F/c^2 = m^6 mod p.
            lift = next(z for z in range(u, p**3, p) if (rhs(C,z)-c*c) % p**3 == 0)
            ks[p**3] = (lift - pow(m,-2,p**3)) % p**3
            residue = 1
        js[p] = (residue*pow(m,-4,p) - c*pow(m,-1,p)) % p
    k = next(i for i in range(40, 40+prod(ks)) if all(i % q == z for q,z in ks.items()))
    j = next(i for i in range(prod(js)) if all(i % q == z for q,z in js.items()))
    a = 1 + k*m*m
    b = c + j*m
    s = m*m
    f = ((a-3*s)*a-1264*s*s)*a + 18496*s**3
    assert f % (c*c) == 0
    d = b*b*(f//(c*c))
    # The new integral model has coefficients 1,(-3d-1)/4,0,-79d^2,289d^3.
    assert (d-1) % (prod(affine)*m) == 0 and d > 0
    # Clear denominators in the transformed cubic, X = u/m^2, Y = v/m^3.
    u, v = d*a, d*b*(f//c)
    h = d*s
    assert v*v == ((u-3*h)*u-1264*h*h)*u + 18496*h**3
    assert gcd(u, m) == 1
    row = []
    for p in (5,11,13,17):
        if m % p == 0:
            row.append(None)
            continue
        x4 = u*pow(m,-2,p) % p
        y8 = (v*pow(m,-3,p)-x4) % p
        row.append((x4*pow(4,-1,p) % p, y8*pow(8,-1,p) % p))
    assert row == [None, None, *target]
    return m, k, j, d, row, u, v


def run():
    for p in (3, 5):
        ells = [ell for ell in (2, 3, 5, 7) if p != ell and no_line(p, ell)]
        print("p", p, "trace", p+1-count(C,p), "no line for", ells)
    limit = cutoff()
    print("weight 2 level", N, "bad factors fixed", BAD, "prime bound", limit)
    for places in (BASE, large_list()):
        m,k,j,d,row,_,_ = twist(places)
        assert isqrt(d)**2 != d
        print("places", len(places), "k", k, "j", j, "D bits", d.bit_length())
        if places == BASE:
            print("m", m, "D", d)
        print("D positive nonsquare, local squares, row at 5 11 13 17", row)


if __name__ == "__main__":
    run()
