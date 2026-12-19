"""Exact joint sign choice for the four sums in notes/signs-input.md."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt, prod

UNITS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def test_row(lo, hi, phase):
    return [(n, UNITS[(phase * n) % 4]) for n in range(lo, hi)]


ROWS = [test_row(32, 64, j) for j in (0, 2, 1)] + [test_row(41, 53, 0)]


def odd_factors(n):
    """The primes occurring an odd number of times, including at 2."""
    assert n >= 1
    s = set()
    p = 2
    while p*p <= n:
        while n % p == 0:
            s.symmetric_difference_update((p,))
            n //= p
        p += 1
    if n > 1:
        s.add(n)
    return frozenset(s)


def combine(a, b):
    c = Counter()
    for s, x in a.items():
        for t, y in b.items():
            c[s ^ t] += x*y
    return c


def expand(row, k):
    """Signed coefficients of |Q|^(2k) and counts before cancellation."""
    terms = [(odd_factors(n), xy) for n, xy in row]
    assert k >= 1 and row and all(xy in UNITS for _, xy in terms)
    pairs, counts = Counter(), Counter()
    for s, (x, y) in terms:
        for t, (u, v) in terms:
            # The imaginary parts cancel between the two orders.
            pairs[s ^ t] += x*u + y*v
            counts[s ^ t] += 1
    actual, total = pairs, counts
    for _ in range(k-1):
        actual, total = combine(actual, pairs), combine(total, counts)
    assert sum(total.values()) == len(row)**(2*k)
    return actual, total


def value(s, signs):
    return prod(signs[p] for p in s)


def choose(rows, k):
    groups = defaultdict(Counter)
    allowance = Counter()
    for row in rows:
        actual, total = expand(row, k)
        for s, count in total.items():
            p = max(s, default=1)
            groups[p][s - {p}] += Fraction(actual[s], len(row)**k)
            allowance[p] += Fraction(count, len(row)**k * isqrt(prod(s)))
    signs, log = {}, []
    for p in range(1, max(n for row in rows for n, _ in row)+1):
        if p > 1 and odd_factors(p) != {p}:
            continue
        cost = sum(c * value(s, signs) for s, c in groups[p].items())
        sign = 1 if cost <= allowance[p] else -1
        if p > 1:
            signs[p] = sign
        else:
            assert sign == 1
        log.append((p, cost, allowance[p], sign))
    return signs, log


def evaluate(rows, k, signs):
    # Evaluate directly using e(n) = e(p)e(n/p), independent of the expansion.
    e = [0, 1]
    for n in range(2, max(n for row in rows for n, _ in row)+1):
        p = next(p for p in signs if n % p == 0)
        e.append(signs[p] * e[n//p])
    sums, score = [], Fraction(0)
    for row in rows:
        x, y = (sum(e[n] * xy[i] for n, xy in row) for i in range(2))
        sums.append((x, y))
        score += Fraction(x*x + y*y, len(row))**k
    return sums, score


def run():
    signs, log = choose(ROWS, 2)
    print("largest prime (1 for squares) | contribution with + | allowance | choice")
    for p, cost, limit, sign in log:
        print(p, cost, limit, f"{sign:+d}", sep=" | ")
    sums, score = evaluate(ROWS, 2, signs)
    comparison, other = evaluate(ROWS, 2, {p: 1 for p in signs})
    assert score == sum(sign * cost for _, cost, _, sign in log)
    print("sums (real, imaginary)", sums)
    print("score", score)
    print("total allowance", sum(limit for _, _, limit, _ in log))
    print("all positive", comparison, "score", other)


if __name__ == "__main__":
    run()
