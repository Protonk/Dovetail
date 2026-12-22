"""Enclosures for W(t)=(t/9)^2 sinc(t/9)^6, with arithmetic centre 1.

F(t) = integral p_F(x) exp(i t x) dx. See reports/zero-editor/README.md.
No equation, prime traces or zero sites here.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Run without -O")

UNIT = 10**12
D = F(2, 3)


def box(lo, hi, scale=UNIT):
    assert lo <= hi
    return (lo*scale)//1, -((-hi*scale)//1)


def log_series(y):
    u = (y-1)/(y+1)
    assert 0 <= u <= F(1, 3)
    return 2*sum(u**j/j for j in range(1, 53, 2))


LOG2 = log_series(F(2))


@lru_cache(None)
def log_box(x):
    """2 atanh after dyadic scaling. Series error below 10^-25."""
    assert F(1, 1024) < x < 2**24
    k, y = 0, F(x)
    while y < 1:
        k -= 1
        y *= 2
    while y > 2:
        k += 1
        y /= 2
    # Log is 1-Lipschitz here. Shorten large exponential denominators.
    l = (y*10**21)//1
    z = k*LOG2 + log_series(F(l, 10**21))
    lo, hi = box(z-F(1, 10**19), z+F(1, 10**19), 10**18)
    return F(lo, 10**18), F(hi, 10**18)


def atan(n, count):
    return sum(F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(count))


def constants():
    m = 100000
    h = F(sum(10**19//i for i in range(1, m+1)), 10**19)
    ll, lr = log_box(m)
    gamma = h-lr-F(1, 2*m), h+F(m, 10**19)-ll-F(1, 2*m+2)
    pi = 16*atan(5, 16)-4*atan(239, 17), 16*atan(5, 17)-4*atan(239, 16)
    return gamma, pi


GAMMA, PI = constants()


def reciprocal():
    """P(x) approximates x/(exp(x)-1) on [0,16/5]. Bound the product residual."""
    a = [F(1, factorial(i+1)) for i in range(101)]
    b = [F(1)]
    for k in range(1, 57):
        b.append(-sum(d*a[k-j] for j, d in enumerate(b)))
    radius = F(16, 5)
    err = sum(radius**k * abs(sum(d*a[k-j] for j, d in enumerate(b)))
              for k in range(57, 101))
    # k >= 101 implies k-j >= 45. The successive ratio is <= 3.2/47.
    err += 2*radius**45*a[45]*sum(abs(d)*radius**j for j, d in enumerate(b))
    assert err < F(2, 10**16)
    return tuple(b)


RECIP = reciprocal()


def piece(mid, shift):
    """Polynomial for p(x+shift) on the piece containing mid."""
    s = 1 if mid+shift >= 0 else -1
    terms = [(F(6-2*k, 9), (-1)**k*comb(6, k)) for k in range(3)]
    factor = -F(9, 2)**6/(81*factorial(3))
    return tuple(factor*comb(3, i)*(-s)**i *
                 sum(a*(v-s*shift)**(3-i) for v, a in terms if v > abs(mid+shift))
                 for i in range(4))


def value(poly, x):
    return sum(a*x**j for j, a in enumerate(poly))


def density(x):
    return value(piece(x, F(0)), x)


@lru_cache(None)
def primitives(x):
    """Integrate x^(j-1) P(x) termwise. Separate the logarithm at j=0."""
    return tuple(sum(a*x**(j+k)/(j+k) for k, a in enumerate(RECIP) if a and j+k)
                 for j in range(4))


def times(a, l, r):
    return (a*l, a*r) if a >= 0 else (a*r, a*l)


@lru_cache(None)
def archimedean(n, w):
    """C(W cos(wt)) in outward integer units."""
    w = F(w)
    assert 0 <= w and w+D <= F(16, 5)
    end = w+D
    exp = sum(end**i/factorial(i) for i in range(61))
    top = exp+2*end**61/factorial(61)
    # Q = sqrt(n)/(2 pi). Integrate the part beyond support exactly.
    nl, nr = log_box(n)
    lo = nl/2-log_box(2*PI[1]*(1-1/top))[1]-GAMMA[1]
    hi = nr/2-log_box(2*PI[0]*(1-1/exp))[0]-GAMMA[0]
    c = density(w)
    lo, hi = times(c, lo, hi)
    knots = sorted({F(0)} | {q + F(2*i, 9) for q in (w, -w)
                             for i in range(-3, 4) if q+F(2*i, 9) > 0})
    prev, area = c, 0
    for a, b in zip(knots, knots[1:]):
        mid = (a+b)/2
        poly = tuple((l+r)/2 for l, r in zip(piece(mid, w), piece(mid, -w)))
        assert value(poly, a) == prev
        prev = value(poly, b)
        area += sum(y*(b**(j+1)-a**(j+1))/(j+1) for j, y in enumerate(poly))
        g = (c-poly[0], -poly[1], -poly[2], -poly[3])
        z = sum(x*(r-l) for x, l, r in zip(g, primitives(a), primitives(b)))
        lo += z
        hi += z
        if g[0]:
            assert a > 0
            l, r = times(g[0], *log_box(b/a))
            lo += l
            hi += r
    assert prev == 0 and area == 0 and knots[-1] == end
    # |p'| < 130, so |c-p_w(x)|/x < 130 even across knots.
    err = 4*130*F(2, 10**16)
    return box(2*(lo-err), 2*(hi+err))

@lru_cache(None)
def multiplier(p, q, j):
    """Enclose log(p) p_W(log(q)-j/20)/q in UNITs. The other shift vanishes."""
    a, b = log_box(q)
    w = F(j, 20)
    assert a+w > D and j > 0
    if a-w >= D or b-w <= -D:
        return 0, 0
    mid = density((a+b)/2-w)
    e = 130*(b-a)/2
    ends = [x*y/q for x in log_box(p) for y in (mid-e, mid+e)]
    return box(min(ends), max(ends))


TRIG = 10**60


def trig(x, sine):
    """Adjacent Taylor sums with degrees 100/102 or 101/103."""
    assert 0 <= x <= 9
    s = int(sine)
    hi = sum((-1)**j * x**(2*j+s)/factorial(2*j+s) for j in range(51))
    lo = hi - x**(102+s)/factorial(102+s)
    return box(lo, hi, TRIG)


def product(a, b):
    xs = [x*y for x in a for y in b]
    return min(xs)//TRIG, -((-max(xs))//TRIG)


def waves(t, count):
    """Chebyshev recurrence for cos(j t/20) at the midpoint."""
    one = trig(t/20, False)
    prev, now = (TRIG, TRIG), one
    for _ in range(count):
        yield now
        l, r = product(one, now)
        prev, now = now, (2*l-prev[1], 2*r-prev[0])


@lru_cache(None)
def witness(k, scale, count):
    """Lower sums of W(t)(1 +/- cos(j t/20)) at a zero and its reflection."""
    assert 0 < k < 80*scale and scale > 0
    t = F(2*k+1, 2*scale)
    l, r = trig(t/9, True)
    # Valid across lobes. A bin straddling a sine zero may contribute zero.
    radius = -(-TRIG//(18*scale))
    mag = max(0, max(l, -r) - radius)
    weight = (2*UNIT*F(mag, TRIG)**6 / F(k+1, 9*scale)**4)//1
    plus, minus = [], []
    for j, (l, r) in enumerate(waves(t, count), 1):
        eps = -((-TRIG*j)//(40*scale))
        plus.append(weight*max(0, TRIG+l-eps)//TRIG)
        minus.append(weight*max(0, TRIG-r-eps)//TRIG)
    return tuple(plus), tuple(minus)
