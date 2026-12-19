"""Finite inputs to the ordinary p-adic rank bound on Stein (1.4.1).

See reports/fable-01 for normalization, external theorems and negative controls.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd
from pathlib import Path
from shutil import which
import subprocess
from tempfile import TemporaryDirectory

from companions import (S, ceil, exp_poly, fourier, pi_hi, pi_lo,
                        rhs, sqrt_box)
from four import C, N, curve

M = 50_000


def trace_lines(limit, *, conductor=N):
    """Optional finite-difference counts. Callers check against direct substitution."""
    assert conductor in (N, 53771) and 3 <= limit <= 380000
    if not which("cc"):
        return None
    flags = ["-DCURVE_53771"] if conductor == 53771 else []
    with TemporaryDirectory() as d:
        exe = Path(d) / "traces"
        subprocess.run(["cc", "-O3", "-std=c99", f"-DLIMIT={limit}", *flags,
                        str(Path(__file__).with_name("traces.c")), "-o", str(exe)], check=True)
        return subprocess.check_output([str(exe)], text=True).splitlines()


def period(cubic=C, starts=(-41, 20, 22)):
    """Least period for du/v with v² = cubic(u), one root per unit interval."""
    roots = []
    for lo in starts:
        hi = lo + 1
        assert rhs(cubic, lo)*rhs(cubic, hi) < 0
        for _ in range(50):
            mid = F(lo + hi, 2)
            if rhs(cubic, mid)*rhs(cubic, lo) < 0:
                hi = mid
            else:
                lo = mid
        roots.append((lo, hi))
    x, y, z = roots
    al, ah = sqrt_box(z[0]-x[1], z[1]-x[0])
    bl, bh = sqrt_box(z[0]-y[1], z[1]-y[0])
    for _ in range(6):
        al, ah, (bl, bh) = (al+bl)/2, (ah+bh)/2, sqrt_box(al*bl, ah*bh)
    return 2*pi_lo/ah, 2*pi_hi/bl  # least real period


def cosine(j, m):
    k = 2*min(j, m-j)
    x = k*pi_lo/m
    # Taylor through degree 25. Bound the argument error using |sin| ≤ 1.
    c = sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(13))
    error = x**26/factorial(26) + k*(pi_hi-pi_lo)/m
    return (c-error)*S//1, ceil((c+error)*S)


def product(a, b):
    values = [u*v for u in a for v in b]
    return min(values), max(values)


def symbol_boxes(coeffs, m, omega, sign=1, *, conductor=N):
    """Return signed intervals before using the lattice. Sign −1 is a control."""
    assert sign in (-1, 1) and gcd(m, conductor) == 1
    rl, rh = sqrt_box(conductor, conductor)
    ql = exp_poly(2*pi_hi/(m*rl), 9)//1
    qh = ceil(exp_poly(2*pi_lo/(m*rh), 8))
    assert 0 < ql <= qh < S
    groups = [[0, 0] for _ in range(m)]
    l = h = S
    for i, v in enumerate(coeffs[1:], 1):
        l, h = l*ql//S, -(-h*qh//S)
        box = groups[i % m]
        box[0] += min(l*v, h*v)//i
        box[1] -= -max(l*v, h*v)//i
    tail = F(2*h*qh, S*(S-qh))
    cos = [cosine(j, m) for j in range(m)]
    units = [a for a in range(m) if gcd(a, m) == 1]
    def integral(a):
        terms = [product(g, cos[j*a % m]) for j, g in enumerate(groups)]
        return [F(sum(x), S*S) for x in zip(*terms)]
    pieces = {a: integral(a) for a in units}
    result = {}
    print("m", m, "q times 10^16", ql, qh, "each tail ≤", ceil(tail*10**9), "/ 10^9")
    for a in units:
        u = pow(conductor*a, -1, m)
        # The Fricke eigenvalue is the negative of the global sign.
        left, right = sorted(sign*v for v in pieces[u])
        lo = pieces[a][0] + left - 2*tail
        hi = pieces[a][1] + right + 2*tail
        result[a] = product((lo, hi), (2/omega[1], 2/omega[0]))
    return result


def symbols(coeffs, m, omega, *, conductor=N):
    """Isolate the unique integer in each enclosure of 2 Re λ(a/m)/Ω+."""
    result = {}
    for a, (l, h) in symbol_boxes(coeffs, m, omega, conductor=conductor).items():
        if ceil(l) != h//1:
            raise ValueError("unresolved symbol", a, m, l, h)
        result[a] = ceil(l)
        if a < m-a:
            print(" ", a, "in", l*10**6//1, ceil(h*10**6), "millionths ->", result[a])
    assert all(result[a] == result[m-a] for a in result)
    return result


def polynomial(p, ap, small, large):
    """Trivial component for 1+p. Stein–Wuthrich use both real components."""
    alpha = ap % p
    weights = []
    for j in range(p):
        value = 0
        for a in range(1, p):
            x = pow(a, p, p*p)*pow(1+p, j, p*p) % (p*p)
            value += (alpha*large[x] - small[x % p])
        weights.append(value*pow(4*alpha**3, -1, p) % p)
    return weights, [sum(comb(j, k)*w for j, w in enumerate(weights)) % p for k in range(p)]


def calculate(c):
    omega = period()
    tables = {}
    print("least period in millionths", omega[0]*10**6//1, ceil(omega[1]*10**6))
    for p in (5, 7):
        print("prime", p, "trace", c[p])
        small = tables[p] = symbols(c, p, omega)
        large = tables[p*p] = symbols(c, p*p, omega)
        weights, coeffs = polynomial(p, c[p], small, large)
        print("weights", weights, "coefficients mod", p, coeffs)
    return tables


if __name__ == "__main__":
    calculate(fourier(C, M, 1, {2: curve()}))
