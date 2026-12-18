"""A second curve with a_5 = -4, fixed in notes/join-input.md."""
from fractions import Fraction as F

from astra import CLASSES, reflection
from charles import period, symbol_boxes
from companions import (S, add_terms, ceil, count, exp_poly, fourier, moments,
                        pi_hi, pi_lo, report, sqrt_box)
from reader import prime
from small import double, points

N, M = 997, 160
CUBIC = (-16, 0, 16)  # u = 4x, v = 4(2y+1), du/v = dx/(2y+1)


def coefficients():
    assert N == -16*(-4)**3-27 and prime(N) and 256 % N
    assert (0, 0) not in {double(-4, 0, 5, x, y) for x, y in points(-4, 0, 5)}
    traces = {p: p+1-count(CUBIC, p) for p in range(3, 3201, 2) if prime(p)}
    traces[2] = 2-sum(1 for _ in points(-4, 0, 2))
    for p in (3, 5, 7, 11):
        assert traces[p] == p-sum(1 for _ in points(-4, 0, p))
    assert traces[N] == 1 and traces[5] == -4
    c = fourier(CUBIC, 3200, 1, {N: traces[N]}, traces=traces)
    assert c[4] == c[2]**2-2 and c[25] == 11 and c[N] == 1
    return c


def isolate(box):
    """z = twice a rational of denominator at most 24, under the external bound."""
    lo, hi = box
    possible = {F(2*n, d) for d in range(1, 25)
                for n in range(ceil(lo*d/2), (hi*d/2)//1+1)}
    if len(possible) != 1:
        raise ValueError("unresolved modular symbol", box)
    return possible.pop()


def run():
    c = coefficients()
    print("model (0,-4,1,0,0) N", N, "a2, a5, a7, a997", c[2], c[5], c[7], c[N])
    first = c[:M+1]
    rl, rh = sqrt_box(N, N)
    cl, ch = 2*pi_lo/rh, 2*pi_hi/rl
    l, u = exp_poly(ch, 17)//1, ceil(exp_poly(cl, 16))
    print("M", M, "q times", S, l, u)
    q = F(u, S)
    tail = 2*q**(M+1)/(1-q)
    fixed = report("Fricke fixed value", *add_terms([i*v for i,v in enumerate(first)], l, u),
                   tail*(M+1+q/(1-q)))
    assert fixed[0] > 0 or fixed[1] < 0
    print("sign +1")
    central = report("L(1)/2", *add_terms(first, l, u), tail)
    (k, lo, hi, radius), = moments(first, cl, ch, u, tail, 6, 64, 64, [2])
    print("cells", k)
    second = report("completed second / 4", lo, hi, radius)
    omega = period(CUBIC, (-1, 1, 15))
    print("least period in millionths", omega[0]*10**6//1, ceil(omega[1]*10**6))
    assert 2*24*max(map(abs, central)) < omega[0]
    print("M", len(c)-1, "reflection", reflection(N))
    boxes = symbol_boxes(c, 25, omega, conductor=N)
    z = {}
    for a, box in boxes.items():
        z[a] = isolate(box)
        if a < 25-a:
            print(a, "in millionths", box[0]*10**6//1, ceil(box[1]*10**6), "->", z[a])
    row = tuple(sum(z[a] for a in group) for group in CLASSES)
    print("five sums", *row)
    return central, second, row


if __name__ == "__main__":
    run()
