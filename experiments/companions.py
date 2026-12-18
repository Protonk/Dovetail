"""Run from the Dovetail root with python3 -B. Only finite checks live here."""
from fractions import Fraction as F
from math import factorial, gcd, isqrt

from small import add_terms, ceil, power, S, coefficients, enclosure, points

if not __debug__:
    raise RuntimeError("Run without -O")

D = 133
R = 26 * D
M = 10000
A = (D, -4*D**2, -12*D**3)
B = (0, -28561*D**2, 1856465*D**3)
P, Q = (1064, 35378), (476, 8722)
pi_lo, pi_hi = F(3141592653589793, 10**15), F(3141592653589794, 10**15)


def atan_sum(n, terms):
    return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms))


assert pi_lo < 16*atan_sum(5, 12)-4*atan_sum(239, 13)
assert pi_hi > 16*atan_sum(5, 13)-4*atan_sum(239, 12)


def rhs(e, x):
    a, b, d = e
    return ((x+a)*x+b)*x+d


def count(e, p):
    square = [-1]*p
    square[0] = 0
    for x in range(1, p):
        square[x*x % p] = 1
    return p+1+sum(square[rhs(e, x) % p] for x in range(p))


def plus(u, v, p, curve=A):
    if u is None or v is None:
        return u or v
    x, y = u
    r, s = v
    if x == r and (y+s) % p == 0:
        return None
    if x == r:
        m = (3*x*x+2*curve[0]*x+curve[1])*pow(2*y, -1, p)
    else:
        m = (s-y)*pow(r-x, -1, p)
    z = (m*m-curve[0]-x-r) % p
    t = (m*(x-z)-y) % p
    assert (t*t-rhs(curve,z)) % p == 0
    return z, t


def project(u, p):
    v = (u[0] % p, u[1] % p)
    w = None
    for _ in range(count(A, p)//5):
        w = plus(w, v, p)
    return w


def witnesses():
    for x, y in [P, Q]:
        assert rhs(A, x) == y*y and rhs(A, x) != (y+1)**2
    for p in (3, 5, 23, 37, 41):
        print(p, "counts", count(A, p), count(B, p))
    assert (count(A, 3), count(B, 3), count(B, 5), count(B, 41)) == (6, 1, 4, 45)
    assert (count(A, 23), count(A, 37)) == (30, 45)
    for p in (23, 37):
        print(p, "projected P,Q", project(P, p), project(Q, p))
    assert project(P, 23) == (14, 1) and project(Q, 23) == (14, 22)
    assert project(P, 37) == (22, 1) and project(Q, 37) == (1, 12)
    assert plus(project(P, 37), project(P, 37), 37) == project(Q, 37)
    # Either test alone kills a nonzero coefficient pair.
    assert {(a,b) for a in range(5) for b in range(5)
            if (a-b)%5 == (a+2*b)%5 == 0} == {(0,0)}
    assert (1-1)%5 == 0 and (1+2)%5 != 0
    assert (3+2)%5 == 0 and (3-1)%5 != 0


def fourier(e, size=M, additive=R, multiplicative=None, *, traces=None):
    multiplicative = multiplicative or {}
    c = [0]*(size+1)
    c[1] = 1
    for p in range(2, size+1):
        if gcd(p, additive)>1 or any(p%j == 0 for j in range(2, isqrt(p)+1)):
            continue
        if p in multiplicative:
            ap = multiplicative[p]
        else:
            ap = p+1-count(e, p) if traces is None else traces[p]
        assert ap*ap <= 4*p
        for j in range(1, size//p+1):
            c[p*j] = ap*c[j]-(p*c[j//p] if p not in multiplicative and j%p == 0 else 0)
    assert all(abs(v)<=2*j for j,v in enumerate(c))
    return c


def exp_poly(x, n):
    assert 0 < x < 1
    s = 1
    for i in range(n, 0, -1):
        s = 1-x*s/i
    return S*s


c_lo, c_hi = 2*pi_lo/R, 2*pi_hi/R
l, u = exp_poly(c_hi,7)//1, ceil(exp_poly(c_lo,6))
q = F(u, S)
tail = 2*F(ceil(q**(M+1)*S), S)/(1-q)
f_tail = tail*(M+1+q/(1-q))
assert (M+1)*c_lo > 1 and c_lo > F(1,600)


def report(label, a, b, cost):
    assert a <= b and cost >= 0
    lo, hi = a-cost, b+cost
    print(label, "in millionths", lo*10**6//1, ceil(hi*10**6),
          "included tail radius <=", ceil(cost*10**6))
    return lo, hi


def center(e):
    c = fourier(e)
    assert c[9] == c[3]**2-3 and c[49] == 0
    f = report("f(1)", *add_terms([i*v for i,v in enumerate(c)], l, u), f_tail)
    assert f[0] > 0  # Fricke then gives sign +1
    interval = report("L/2", *add_terms(c,l,u), tail)
    return c, interval


def moments(c, low_c, high_c, initial, omitted, bound, cutoff, mesh, orders):
    """Positive even orders for sign +1. 'bound' is an upper bound for 1/c."""
    assert 1 < bound*low_c and len(c)*low_c > 1
    assert all(r >= 2 and r%2 == 0 for r in orders)
    lower = {r: F(0) for r in orders}
    upper = lower.copy()
    y, k, prev = F(1), 0, initial
    while y < cutoff:
        y *= F(mesh+1, mesh)
        a = F((y*low_c*S/64)//1, S)
        b = F(ceil(y*high_c*S/64), S)
        left, right = power(exp_poly(b,17)//1, ceil(exp_poly(a,16)), 64)
        low, high = add_terms(c, left, prev)
        for r in orders:
            weight = F((k+1)**r-k**r, factorial(r))
            lower[r] += low*weight
            upper[r] += high*weight
        k += 1
        prev = right
    radius = omitted+2*bound*F(prev,S-prev)
    for r in orders:
        # Multiply by log(1+1/mesh)^r, including for negative endpoints.
        lo = lower[r]/(mesh+1 if lower[r] > 0 else mesh)**r
        hi = upper[r]/(mesh+1 if upper[r] < 0 else mesh)**r
        yield k, lo, hi, radius


def second(c):
    (k, lo, hi, radius), = moments(c, c_lo, c_hi, u, tail, 600, 16384, 32, [2])
    assert lo > 0 and k == 316
    assert report("completed second / 4", lo, hi, radius)[0] > 3


def sqrt_box(a,b):
    assert 0 < a <= b
    return F(isqrt(a*S*S//1), S), F(1+isqrt(b*S*S//1), S)


def period_b():
    # Cubic for the untwisted 676E1. Coordinates in millionths.
    roots = []
    for n in (-195128346,95397031,99731314):
        a,b = F(n,10**6), F(n+1,10**6)
        e = (0,-28561,1856465)
        assert rhs(e,a)*rhs(e,b) < 0
        roots.append((a,b))
    x,y,z = roots
    al,ah = sqrt_box(z[0]-x[1], z[1]-x[0])
    bl,bh = sqrt_box(z[0]-y[1], z[1]-y[0])
    for _ in range(4):
        al, ah, (bl,bh) = (al+bl)/2, (ah+bh)/2, sqrt_box(al*bl,ah*bh)
    return 2*pi_lo/ah, 2*pi_hi/bl


def check_389():
    w,c = coefficients(389,1,-2,48)
    assert w == 1
    lo,hi = enclosure(389,c,0)
    assert lo < 0 < hi and max(abs(lo),hi)*2*24 < F(1,6)
    print("389, L/2 in millionths", lo*10**6//1, ceil(hi*10**6))
    assert [1+len(list(points(1,-2,p))) for p in (3,7)] == [6,13]


if __name__ == "__main__":
    check_389()
    print("Twists", A,B, "q bracket times",S,l,u)
    witnesses()
    ca, (la,ha) = center(A)
    assert la < 0 < ha and 2*max(-la,ha)*12*16 < 1
    second(ca)
    _, (lb,hb) = center(B)
    pl,ph = period_b()
    dl,dh = sqrt_box(D,D)
    assert 0 < lb and 224 < 2*lb*dl/ph < 225 < 2*hb*dh/pl < 226
    print("B0 period in millionths",pl*10**6//1,ceil(ph*10**6))
    print("B twist ratio in millionths",2*lb*dl/ph*10**6//1,ceil(2*hb*dh/pl*10**6))
