"""Two decreasing polynomials for a reader of finitely many samples and modes.

Ascending coefficients in z=t². All arithmetic is rational. A missing
Bernstein certificate is not a verdict on a derivative.
"""
from fractions import Fraction as F
from math import comb
from itertools import zip_longest


def add(a, b):
    return tuple(x+y for x, y in zip_longest(a, b, fillvalue=F(0)))


def scale(u, a):
    return tuple(u*x for x in a)


def times(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for k, y in enumerate(b):
            out[i+k] += x*y
    return tuple(out)


def value(a, x):
    y = F(0)
    for c in reversed(a):
        y = y*x+c
    return y


def radii(m):
    if type(m) is not int or m < 1:
        raise ValueError("positive integral half-degree required")
    return tuple(F(i, m) for i in range(m))+(1-F(1, 2*m), F(1))


def mask(sites, L):
    """An even perturbation with zeros at all supplied radii."""
    if type(L) is not int or L < 0:
        raise ValueError("nonnegative integral mode required")
    h = (F(0), F(1))
    for a in sites:
        h = times(h, (F(1), F(-1)/(a*a)))
    x = (F(1), F(-2))
    u, v = (F(1),), x
    for _ in range(L):
        u, v = v, add(times(scale(2, x), v), scale(-1, u))
    return times(h, u)


def modes(a):
    """Ordinary Chebyshev coefficients, including the actual constant.
    Expand cos(theta)^(2j) by the binomial theorem independently of mask.
    """
    return tuple(sum(F(c)*comb(2*j, j-k)*(2 if k else 1)/4**j
                     for j, c in enumerate(a) if j >= k)
                 for k in range(len(a)))


def bernstein(a):
    n = len(a)-1
    return tuple(sum(a[j]*F(comb(k, j), comb(n, j)) for j in range(k+1))
                 for k in range(n+1))


def halves(b):
    left, right = [], []
    while b:
        left.append(b[0])
        right.append(b[-1])
        b = tuple((x+y)/2 for x, y in zip(b, b[1:]))
    return tuple(left), tuple(reversed(right))


def decreasing(a, depth):
    """Return a dyadic cover carrying positive lower bounds on -d/dz."""
    diff = tuple(-j*a[j] for j in range(1, len(a)))

    def certify(b, lo, hi, d):
        if min(b) > 0:
            return [(lo, hi, min(b))]
        if d == 0 or min(b[0], b[-1]) <= 0:
            return []
        x, y = halves(b)
        mid = (lo+hi)/2
        p = certify(x, lo, mid, d-1)
        q = certify(y, mid, hi, d-1)
        return p+q if p and q else []
    return certify(bernstein(diff), F(0), F(1), depth)


G = (F(1), F(0), F(-1))


def pair(M, N, epsilon):
    if type(N) is not int or N < 0 or type(M) is not int or M < 1:
        raise ValueError("require M >= 1 and N >= 0")
    sites = sorted({a for m in range(1, M+1) for a in radii(m) if a})
    L = (N+2+2*len(sites))//2+1
    D = mask(sites, L)
    return add(G, scale(-epsilon, D)), D, sites, L


def determinant(x, y, z):
    a, b, c = x
    d, e, f = y
    g, h, i = z
    return a*(e*i-h*f)-b*(d*i-g*f)+c*(d*h-g*e)


def degree():
    h = mask([F(1, 2), F(3, 4), F(1)], 0)
    cols = [modes((F(0),)*j+h)[:3] for j in range(4)]
    print("H", *h)
    print("cols")
    for c in cols:
        print(*c)
    ds = [(-1)**i*determinant(*(cols[:i]+cols[i+1:])) for i in range(4)]
    print("minors", *ds)
    v = scale(1/ds[0], ds)
    d = times(h, v)
    print("v", *v, "D", *d, "modes", *modes(d))
    for power in range(12):
        q = F(1, 2**power)
        a = add(G, scale(-q, d))
        cover = decreasing(a, 10)
        if cover:
            print("cover at", q, len(cover), min(b for _, _, b in cover))
            return a
    raise ValueError("no decreasing rival certified")


def main():
    M, N = 2, 5
    for power in range(3, 15):
        eps = F(1, 2**power)
        f, d, sites, L = pair(M, N, eps)
        check = decreasing(f, 10)
        print("epsilon", eps, "certified intervals", len(check))
        if check:
            break
    assert check
    print("M N L", M, N, L, "positive radii", *sites)
    print("F in z", *f)
    print("D even modes including constant", *modes(d))
    print("F even modes including constant", *modes(f))
    print("G even modes including constant", *modes(G))
    print("with one lower L, D even modes", *modes(mask(sites, L-1)))
    for lo, hi, floor in check:
        print("interval", lo, hi, "lower bound on -F'", floor)
    for a in [F(0), *sites]:
        print("radius", a, "F G", value(f, a*a), value(G, a*a))


if __name__ == '__main__':
    main()
