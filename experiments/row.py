"""The conductor-53771 candidate fixed in notes/row-input.md."""
from fractions import Fraction as F
from math import gcd

from astra import CLASSES, reflection
from charles import period, polynomial, symbols, trace_lines
from companions import (S, add_terms, ceil, count, exp_poly, fourier, moments,
                        pi_hi, pi_lo, plus, report, rhs, sqrt_box)
from reader import prime

N, M, SIZE = 53771, 1200, 25000
MODEL = (1, 0, 0, -30, 41)
CUBIC = (1, -480, 2624)
POINTS = ((-5, 11), (1, 3))


def local():
    a, b, d, e, g = MODEL
    h, j, k = a*a+4*b, a*d+2*e, d*d+4*g
    assert CUBIC == (h, 8*j, 16*k)
    delta = -h*h*((h*k-j*j)//4)-8*j**3-27*k*k+9*h*j*k
    assert prime(17) and prime(3163) and N == 17*3163
    assert delta == 17*N and gcd(h*h-24*j, delta) == 1
    assert count(CUBIC, 3) == 3 and count(CUBIC, 5) == 10
    print("model", MODEL, "delta", delta, "c4", h*h-24*j, "N", N)
    for p, expected in [(5, (False, True)), (7, (True, False))]:
        doubles = {plus((x,y), (x,y), p, CUBIC) for x in range(p) for y in range(p)
                   if (y*y-rhs(CUBIC, x)) % p == 0}
        doubles.add(None)
        pts = [(4*x, 4*(2*y+x)) for x,y in POINTS]
        assert all(v*v == rhs(CUBIC, u) for u,v in pts)
        is_double = tuple((u % p, v % p) in doubles for u,v in pts)
        assert is_double == expected
        print("p", p, "point is double", is_double)
    a2 = 2-sum((y*y+x*y-x**3+30*x-41) % 2 == 0 for x in range(2) for y in range(2))
    assert a2 == -1
    return a2


def coefficients(size, a2):
    lines = trace_lines(size, conductor=N)
    if lines is None:
        traces = {p: p+1-count(CUBIC, p) for p in range(3, size+1, 2) if prime(p)}
    else:
        traces = dict(tuple(map(int, line.split())) for line in lines)
    for p in (3, 5, 7, 17, 41, 331, 3163, max(traces)):
        assert p+1-count(CUBIC, p) == traces[p]
    assert traces[17] == 1 and traces[3163] == -1
    c = fourier(CUBIC, size, 1, {17: 1, 3163: -1}, traces={2: a2, **traces})
    assert c[4] == -1 and c[25] == 11 and c[289] == 1
    return c


def analytic(c, omega):
    first = c[:M+1]
    rl, rh = sqrt_box(N, N)
    cl, ch = 2*pi_lo/rh, 2*pi_hi/rl
    l, u = exp_poly(ch, 9)//1, ceil(exp_poly(cl, 8))
    print("M", M, "q times", S, l, u)
    q = F(u, S)
    tail = 2*F(ceil(q**(M+1)*S), S)/(1-q)
    fixed = report("Fricke fixed value", *add_terms([i*v for i,v in enumerate(first)], l, u),
                   tail*(M+1+q/(1-q)))
    assert fixed[0] > 0 or fixed[1] < 0
    print("sign +1")
    central = report("L(1)/2", *add_terms(first, l, u), tail)
    assert 2*24*max(map(abs, central)) < omega[0]
    result = {}
    for r, (k, a, b, t) in zip((2, 4), moments(first, cl, ch, u, tail, 40, 1024, 64, [2, 4])):
        print("cells", k)
        result[r] = report(f"completed order {r} / (2·{r}!)", a, b, t)
    return result


def run():
    c = coefficients(SIZE, local())
    print("a2, a5, a7, a17, a3163", c[2], c[5], c[7], c[17], c[3163])
    omega = period(CUBIC, (-25, 5, 17))
    print("least period in millionths", omega[0]*10**6//1, ceil(omega[1]*10**6))
    bounds = analytic(c, omega)
    print("M", len(c)-1, "reflection", reflection(N))
    small, large = (symbols(c, m, omega, conductor=N) for m in (5, 25))
    row = [sum(large[a] for a in group) for group in CLASSES]
    print("five sums", row)
    w, coeffs = polynomial(5, c[5], small, large)
    print("weights", w, "coefficients mod 5", coeffs)
    return c, bounds, small, large, row


if __name__ == "__main__":
    run()
