"""Enclose the even completed second derivative divided by four. See notes/strip.md."""
from fractions import Fraction as F
from math import factorial, isqrt

from charles import trace_lines
from companions import fourier
from four import N, C
from row import N as CONTROL, coefficients

BITS, STEP, LAST = 1024, 80, 960
S = 1 << BITS
UNIT = 10**280


def up(n, d):
    return -(-n // d)


def multiply(a, b):
    """Fixed point product. Right interval is nonnegative."""
    x, y = a
    l, r = b
    assert 0 <= l <= r and x <= y
    return x*(l if x >= 0 else r) // S, up(y*(r if y >= 0 else l), S)


def exp_box(a, b):
    """exp on 0 <= a/S <= b/S <= 4096."""
    assert 0 <= a <= b <= 4096*S
    x, y = a >> 16, up(b, 1 << 16)
    lo = hi = left = right = S
    i = 0
    while right > 1:
        i += 1
        left, right = left*x // (i*S), up(right*y, i*S)
        lo += left
        hi += right
    hi += 1  # remaining terms smaller than the last, geometric ratio <= 1/16
    for _ in range(16):
        lo, hi = multiply((lo, hi), (lo, hi))
    return lo, hi


def initial(n):
    def atan(d, count):
        return sum(F((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(count))
    pi_l = 16*atan(5, 240) - 4*atan(239, 71)
    pi_r = 16*atan(5, 241) - 4*atan(239, 70)
    root = isqrt(n*S*S)
    lo, hi = 2*S*S*pi_l/(root+1), 2*S*S*pi_r/root
    c = int(lo), up(hi.numerator, hi.denominator)
    assert F(314, 100) < pi_l < pi_r < F(22, 7)
    assert S < 78*c[0] and c[1]*35 < S
    return c


def terms(n):
    size = 78*650
    if n == CONTROL:
        return coefficients(size, -1)
    assert n == N
    lines = trace_lines(size)
    traces = dict(tuple(map(int, line.split())) for line in lines) if lines else None
    return fourier(C, size, 1, {2: -1}, traces=traces)


def sample(t, a):
    """H(v) at t=c exp(v), with finite rounding and infinite Fourier tail."""
    l, r = t
    assert S < 78*l <= 78*r
    m = up(650*S, l) if l < 650*S else 0
    assert m < len(a)
    # Once (m+1)t >= 650, sum of 2n q^n for n>m <= 2(m+1)*80^2*10^-280.
    tail = up(2*(m+1)*80**2*S, UNIT)
    if m == 0:
        return multiply((-tail, tail), t), m
    u, v = exp_box(l, r)
    q, qhi = S*S//v, up(S*S, u)
    assert 0 <= q <= qhi and 80*(S-qhi) >= S
    total = 0
    for i in range(m, 0, -1):
        total = ((total + (a[i] << BITS))*q) >> BITS
    error = tail + 4*80**3*(qhi-q)
    return multiply((total-error, total+m+error), t), m


def budgets():
    # 10 < exp(2.303), 272*2.303 < 2*pi*80*1.25.
    assert sum(F(2303, 1000)**j/factorial(j) for j in range(22)) > 10
    assert 272*2303 < 2*3140*STEP*5//4 and 280*2303 < 650000
    assert F(5, 4)**2/2 < F(4, 5)
    alias = F(15000, 10**272-1)
    grid = F(4*2001, 10**800)
    return alias, grid


def evaluate(n):
    a = terms(n)
    assert a[0] == 0 and all(abs(v) <= 2*i for i,v in enumerate(a))
    t = initial(n)
    step = exp_box(S//STEP, up(S,STEP))
    left = right = count = 0
    for k in range(1, LAST+1):
        t = multiply(t, step)
        (lo, hi), m = sample(t, a)
        left += k*k*lo
        right += k*k*hi
        count += m
    assert LAST == 12*STEP and t[0] > 2000*S
    alias, grid = budgets()
    factor = 2*STEP**3*S
    finite = left*UNIT//factor, up(right*UNIT, factor)
    cost = up((alias+grid).numerator*UNIT, (alias+grid).denominator)
    print("conductor", n, "positive sign, samples", LAST, "terms", count)
    print("finite grid with Fourier and rounding, units 1e-280", *finite)
    print("alias and grid tails together, same units <=", cost)
    return finite[0]-cost, finite[1]+cost


def run():
    print("x = completed second derivative / 4, step 1/80, scale 2^1024")
    for n in (N, CONTROL):
        lo, hi = evaluate(n)
        print("x in units 1e-280", lo, hi)


if __name__ == "__main__":
    run()
