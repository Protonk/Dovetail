"""The orbit on 446d1 and finite consequences of the local bounds.

This checks arithmetic in Q(zeta_25) and the small amount of bookkeeping
in notes/first-layer.md. It does not compute a Selmer group by descent.
"""
from math import gcd

from companions import count, plus
from reader import prime
from row import CUBIC as CONTROL

H = (1, 7, 18, 24)
CUBIC = (-3, -64, 256)  # 446d1, u=4x, v=4(2y+x)


def period(i):
    coset = {pow(2, i, 25)*h % 25 for h in H}
    return [int(k in coset) for k in range(25)]


def multiply(a, b):
    return [sum(a[i]*b[(j-i) % 25] for i in range(25)) for j in range(25)]


def reduce25(a):
    """Divide by Phi_25 = 1 + X^5 + X^10 + X^15 + X^20."""
    return tuple(a[i]-a[20+i % 5] for i in range(20))


def point(i, second=-1):
    t, u = period(i), period(i+1)
    x = [int(j == 0)-u[j] for j in range(25)]
    y = [x[j]+second*t[j] for j in range(25)]
    xx, xy, yy = multiply(x, x), multiply(x, y), multiply(y, y)
    xxx = multiply(xx, x)
    error = [yy[j]+xy[j]-xxx[j]+xx[j]+4*x[j]-4*(j == 0) for j in range(25)]
    return reduce25(x), reduce25(y), reduce25(error)


def orbit():
    assert set(H) == {k for k in range(25) if pow(k, 4, 25) == 1}
    assert len({tuple(period(i)) for i in range(5)}) == 5
    pts = [point(i) for i in range(5)]
    assert all(not any(r) for _, _, r in pts)
    assert len({x for x, _, _ in pts}) == 5
    print("446d1, first layer at 5, conjugate points", len(pts))
    print("x, y, equation error in powers 0..19 of zeta_25")
    for v in pts[0]:
        print(*v)
    sizes = []
    for p in (7, 151):
        assert prime(p) and 446 % p and p % 25 in H
        sizes.append(count(CUBIC, p))
        print("split prime", p, "point count", sizes[-1])
    a, b = sizes
    assert gcd(a, b) == 1 and b % 7 and a % 151
    return pts


def local_point():
    """The point (-5,11) on the control has nonzero 5-part after reduction."""
    x, y = -5, 11
    p = 5
    u, v = 4*x, 4*(2*y+x)
    assert count(CONTROL, p) == 10
    twice = plus((u % p, v % p), (u % p, v % p), p, CONTROL)
    assert twice is not None
    print("53771, mod 5, point and double in cubic coordinates", (u % p, v % p), twice)
    return twice


def exponents(bound, losses):
    """e is the log index of TX in Y. d is the local loss at a layer."""
    return [(e, d, (e-d)//2) for e in range(bound+1) for d in losses
            if e >= d and (e-d) % 2 == 0]


def selmer_log(rank, m, n, k):
    """log_p size, conditional on Sha[p^infty] = (Z/p^(m+n))^2."""
    return rank*k + 2*min(k, m+n)


def run():
    orbit()
    local_point()
    print("possible (e, d, m) on Stein at 7", exponents(1, (0,)))
    print("possible (e, d, m) on 53771 at 5", exponents(4, (0, 1)))
    for m in range(3):
        print("53771 at 5, m", m, "log indices for 5, 25, 125",
              [selmer_log(2, m, 1, k)-selmer_log(2, m, 0, k) for k in (1, 2, 3)])


if __name__ == "__main__":
    run()
