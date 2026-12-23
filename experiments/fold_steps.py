"""Interpolate the Runge function as an increasing target on half the grid."""
from fractions import Fraction as F
from math import prod

from chebyshev import account, error, interval, steps, weights


def fold(t):
    return 1-2*t*t


def rising(s):
    return F(2)/(27-25*s)


def folded_row(n, x):
    if n <= 0 or n % 2:
        raise ValueError("positive even n required")
    paired = {}
    for t, w in weights(n, x):
        s = fold(t)
        paired[s] = paired.get(s, 0)+w
    # Interpolate independently on just the distinct folded nodes.
    nodes = sorted(paired)
    assert len(nodes) == n//2+1
    reduced = [(s, prod((fold(x)-t)/(s-t) for t in nodes if t != s)) for s in nodes]
    assert dict(reduced) == paired
    return reduced


def ledger(n):
    x = 1-F(1, n)
    cuts = steps(folded_row(n, x), fold(x))
    contributions = [(s, r*(rising(s)-rising(t))) for (t, _), (s, r) in zip(cuts, cuts[1:])]
    assert sum(v for _, v in contributions) == account(cuts, rising) == error(n, x)
    return cuts, contributions


def main():
    print("n, threshold s and signed step error, threshold s and largest signed contribution")
    print("   by absolute magnitude, positive subtotal, negative subtotal, net")
    for n in (8, 16, 32, 64):
        cuts, costs = ledger(n)
        a, worst = max(cuts, key=lambda p: abs(p[1]))
        b, largest = max(costs, key=lambda p: abs(p[1]))
        plus = sum(v for _, v in costs if v > 0)
        minus = sum(v for _, v in costs if v < 0)
        def show(v):
            return interval((v, v), 6)
        print(n, a, show(worst), b, show(largest), show(plus), show(minus), show(plus+minus))


if __name__ == '__main__':
    main()
