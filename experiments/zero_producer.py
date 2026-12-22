"""Check sign changes by the Mellin signal. See reports/zero-editor/README.md."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path

from strip import N, S, exp_box, initial, multiply, sample, terms, up

HERE = Path(__file__).resolve().parents[1] / "reports" / "zero-editor"
STEP = 48
LAST = 10 * STEP


def signal():
    a = terms(N)
    assert len(a) == 78*650+1 and N == 234446
    t = initial(N)
    step = exp_box(S//STEP, up(S, STEP))
    grid = []
    for k in range(LAST+1):
        if k:
            t = multiply(t, step)
        grid.append(sample(t, a)[0])
    assert t[0] > 280*S
    return grid


def cosine_steps(omega):
    assert 0 < omega <= 80
    x = F(omega)/STEP
    hi = sum((-x*x)**j/factorial(2*j) for j in range(113))
    lo = hi-x**226/factorial(226)
    c = (lo*S)//1, -((-hi*S)//1)
    prev, now = (S, S), c
    for _ in range(LAST):
        yield now
        a, b = box_product(now, c)
        prev, now = now, (2*a-prev[1], 2*b-prev[0])


def box_product(a, b):
    products = [x*y for x in a for y in b]
    return min(products)//S, up(max(products), S)


def complete(omega, grid):
    assert len(grid) == LAST+1
    left, right = grid[0]
    for c, h in zip(cosine_steps(omega), grid[1:]):
        p, q = box_product(c, h)
        left += 2*p
        right += 2*q
    # Contour shift 1 and mesh 1/48, plus the omitted log grid past 10.
    assert sum(F(2303, 1000)**j/factorial(j) for j in range(22)) > 10
    assert 96*3140-80000 > 95*2303 and 121*2303 < 280000
    tail = F(2496, 10**95-1)+F(16, 10**121)
    return F(left, S*STEP)-tail, F(right, S*STEP)+tail


def endpoints(grid, starts, scale):
    end = 0
    for k in starts:
        assert end <= k and k > 0
        end = k+1
        a = complete(F(k, scale), grid)
        b = complete(F(k+1, scale), grid)
        yield k, a, b


def opposite(a, b):
    return (a[1] < 0 < b[0]) or (b[1] < 0 < a[0])


def run():
    grid = signal()
    starts = [int(t) for t in (HERE / "positive.txt").read_text().split()]
    coarse = [k // 10000 for k in starts if k < 16*10**6]
    print("Stein 234446 sign +, g(it), mesh 1/48, |u| <= 10, 1024 fractional bits")
    print("Each row gives k and the two endpoint enclosures in units of 1e-80.")
    failures = []
    for scale, sites in ((100, coarse), (10**6, starts)):
        print("open (k, k+1) /", scale, "count", len(sites))
        for k, a, b in endpoints(grid, sites, scale):
            print(k, *(n for x,y in (a,b) for n in (x*10**80//1, -((-y*10**80)//1))))
            if not opposite(a, b):
                failures.append((k, scale))
    print("unresolved", failures)
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    run()
