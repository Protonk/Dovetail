"""Three semistable examples y²+y=x³+a x²+b x. See notes/small.md for proofs."""
from fractions import Fraction as F
from math import isqrt
from reader import prime

# N, a, b, rational points. In the last row their sum is (-2,-1).
MODELS = [(11, -1, 0, []), (37, 0, -1, [(0, 0)]),
          (389, 1, -2, [(0, 0), (1, 0)])]


def rhs(a, b, x):
    return x**3 + a*x*x + b*x


def points(a, b, p):
    for x in range(p):
        for y in range(p):
            if (y*y+y-rhs(a, b, x)) % p == 0:
                yield x, y


def double(a, b, p, x, y):
    if (2*y+1) % p:
        m = (3*x*x+2*a*x+b)*pow(2*y+1, -1, p)
        u = (m*m-a-2*x) % p
        return u, (m*(x-u)-y-1) % p


def rank_cap(n, a, b):
    """Apply the case analysis in notes/small.md to the three saved models."""
    if not any((n, a, b) == row[:3] for row in MODELS):
        raise ValueError("no descent argument here for this model")
    # discriminant of the 2-division polynomial with t=2x, equal to 4Δ
    h, k = 2*a, 4*b
    d = h*h*k*k-4*k**3-8*h**3-108+36*h*k
    assert prime(n) and abs(d) == 4*n and (16*a*a-48*b) % n
    f = lambda t: t**3+h*t*t+k*t+2
    assert all(f(t) for t in (1, -1, 2, -2))
    bound = isqrt((4*abs(d) if d > 0 else 64*abs(d)//9)//81)
    roots = {p: [t for t in range(p) if f(t) % p == 0]
             for p in range(3, bound+1) if prime(p)}
    assert f(0) == 2 and (roots == {} or
           (roots == {3: [1], 5: [], 7: []} and f(1) == -3))
    print(f"Δ={d//4}, f(t)=t³+({h})t²+({k})t+2, Minkowski ≤ {bound}, odd roots {roots}")
    return 1 if d < 0 else 2


def point_witnesses(n, a, b, basis):
    """Check every nonempty subset sum for the indicated lists only."""
    if (n, a, b, basis) not in MODELS:
        raise ValueError("no subset list here for these points")
    combos = list(basis)
    if len(basis) == 2:
        assert basis == [(0, 0), (1, 0)] and a == 1
        combos.append((-2, -1))
    for x, y in combos:
        assert y*y+y == rhs(a, b, x)
        for p in range(3, 100):
            if prime(p) and p != n:
                twice = {double(a, b, p, u, v) for u, v in points(a, b, p)}
                if (x % p, y % p) not in twice:
                    print(f"  {(x,y)} outside 2E(F_{p})")
                    break
        else:
            raise ValueError("no independence certificate found")
    return len(basis)


def algebra(n, a, b, basis):
    cap = rank_cap(n, a, b)
    point_witnesses(n, a, b, basis)
    return cap


def coefficients(n, a, b, size):
    ap = {p: p-sum(1 for _ in points(a, b, p))
          for p in range(2, max(size, n)+1) if (p == 2 or prime(p)) and (p <= size or p == n)}
    assert abs(ap[n]) == 1
    c = [0, 1]
    for i in range(2, size+1):
        p = next(p for p in ap if i % p == 0)
        j = i//p
        c.append(ap[p]*c[j] - (p*c[j//p] if not j % p and p != n else 0))
    return ap[n], c


# Directed rounding, using scaled integers for repeated positive products.
S = 10**16
H = 64


def ceil(x):
    return -(-x.numerator // x.denominator)


def exp_bounds(n):
    # 3.14159 < π < 3.14160, squared rational bounds for sqrt(n)
    root = isqrt(n*10**12)
    low, high = F(6283180, H*(root+1)), F(6283200, H*root)
    def series(x, m):
        assert 0 < x < 1
        acc = F(1)
        for j in range(m, 0, -1):
            acc = 1-x*acc/j
        return acc*S
    return series(high, 11)//1, ceil(series(low, 10))


def power(lo, hi, m):
    l = u = S
    for _ in range(m):
        l, u = l*lo//S, (u*hi+S-1)//S
    return l, u


def add_terms(c, lo, hi):
    """Enclose sum a_j exp(-c*j*y)/j, before bounding the omitted terms."""
    lower = upper = 0
    l = u = S
    for j, v in enumerate(c[1:], 1):
        l, u = l*lo//S, (u*hi+S-1)//S
        lower += min(v*l, v*u)//j
        upper -= (-max(v*l, v*u))//j
    return F(lower, S), F(upper, S)


def enclosure(n, c, r):
    # Enclose the normalized completed derivative divided by 2*r!.
    m = len(c)-1
    l, u = exp_bounds(n)
    low, high = power(l, u, H)
    q = F(high, S)
    assert 6*(m+1) >= isqrt(n)+1
    tail = 2*q**(m+1)/(1-q)
    if r == 0:
        lo, hi = add_terms(c, low, high)
        return lo-tail, hi+tail
    assert r in (1, 2)
    # On [i/H,(i+1)/H] enclose exp and 1/y by endpoints.
    # Bound log by integrating 1/y with left and right sums.
    a = b = loglo = loghi = 0
    for i in range(H, 32*H):
        left, right = low*l//S, (high*u+S-1)//S
        lo, hi = add_terms(c, left, high)
        lognext = loghi + (S+i-1)//i
        wl = F(loglo if r == 2 else S, S*(i+1))
        wu = F(lognext if r == 2 else S, S*i)
        a += min(lo*wl, lo*wu)
        b += max(hi*wl, hi*wu)
        loglo += S//(i+1)
        loghi = lognext
        low, high = left, right
    # |a_j/j| ≤ 2, weight ≤ 1 and c > 1/4. Extend the y-tail to all j.
    tail += 8*q**32/(1-q**32)
    return a-tail, b+tail


def demo():
    for n, a, b, basis in MODELS:
        print(f"N={n}, [0,{a},1,{b},0], points {basis}")
        cap = algebra(n, a, b, basis)
        w, c = coefficients(n, a, b, 48)
        cap -= (cap - int(w == -1)) % 2
        assert cap == len(basis)
        print("  sign", w, "descent + Selmer parity cap", cap)
        for r in range(3):
            if (-1)**r != w:
                continue
            lo, hi = enclosure(n, c, r)
            print(f"  Λ̃^({r})(1)/(2·{r}!) in [{(lo*10**6)//1},{ceil(hi*10**6)}] / 10^6")
            if lo > 0 or hi < 0:
                break
        assert lo > 0 and r == len(basis)


if __name__ == "__main__":
    demo()
