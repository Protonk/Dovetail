"""Exact local arithmetic before any zero computation."""
from itertools import combinations
from math import gcd, prod


def factors(n):
    n = abs(n)
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return result + ([n] if n > 1 else [])


def delta(a, b):
    return -64*a**3 - 27*(1+4*b)**2


def trace(a, b, p):
    # Counts all points on the plane cubic, including the nonsingular infinity.
    ys = [0]*p
    for y in range(p):
        ys[y*(y+1) % p] += 1
    return p - sum(ys[(x**3+a*x+b) % p] for x in range(p))


def select():
    by_conductor = {}
    for a in range(-30, 31):
        for b in range(-30, 31):
            d = delta(a, b)
            if not d or gcd(d, 48*a) != 1:
                continue
            bad = factors(d)
            n = prod(bad)
            if n > 2000:
                continue
            ap = tuple(trace(a,b,p) for p in bad)
            assert all(t in (-1,1) for t in ap)
            sign = -prod(-t for t in ap)
            if sign == 1:
                by_conductor.setdefault(n, []).append((a,b,trace(a,b,2),bad,ap,d))
    for n in sorted(by_conductor):
        for e, f in combinations(by_conductor[n], 2):
            if e[2] != f[2]:
                return n,e,f
    raise RuntimeError('No pair within frozen family')


if __name__ == '__main__':
    print(select())
