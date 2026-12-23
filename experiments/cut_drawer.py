"""The same distance and envelope files, with one boundary estimate."""
from fractions import Fraction as F
from itertools import product
from math import gcd

from run_distances import ENVELOPES, distances, runs, sorted_runs
from turnpike import placements, SLIPS

A, B = map(runs, ENVELOPES)
PUBLIC = (1, -3, -2, 6, 1, -1, -4, 2)
SHARP = (-3, -22, 7, 22, 16, -20, 22, -22)
LINEAR = (13, -13, 3, 13, 14, -8, -9, -13)


def peaks(row):
    high = max(map(abs, row))
    return [i+1 for i, x in enumerate(row) if abs(x) == high]


def weights(s):
    """Include the hidden boundary with negative weight."""
    return tuple(x-y for x, y in zip((0,)+s, s+(0,)))


def terms(row, s):
    return tuple(a*b for a, b in zip(row, s))


def rule(s):
    row = weights(s)
    if row[2] >= 0:
        raise ValueError("need a negative weight at the probe")
    return tuple(F(w, -row[2]) for w in row)


def predict(z, s):
    return sum(w*x for i, (w, x) in enumerate(zip(rule(s), z)) if i != 2)


def moment(s):
    return sum(j*u for j, u in enumerate(s, 1))


def extend(v, a, b, c):
    """Solve the four homogeneous equations. Multiply through by ten."""
    return (27*v+11*a+14*b+25*c, -40*v-10*a-10*b-20*c,
            9*v+7*a+8*b+5*c, -6*v-18*a-22*b-20*c, 10*v, 10*a, 10*b, 10*c)


def require(s):
    assert sum(s) == moment(s) == sum(terms(A, s)) == sum(terms(B, s)) == 0


def search(limit, strict=True):
    """First search, preserved before deriving the obstruction."""
    for v in range(1, limit+1):
        for a, b, c in product(range(-v+1, v), repeat=3):
            raw = extend(v, a, b, c)
            if any(abs(x) >= 10*v or x % 10 for x in raw[:4]):
                continue
            s = tuple(x//10 for x in raw)
            if s[1] == s[2]:
                continue
            if s[1] > s[2]:
                s = tuple(-x for x in s)
            if strict and (0 in s or 0 in weights(s)):
                continue
            require(s)
            if peaks(terms(B, s)) == [3]:
                return s, weights(s), terms(A, s), terms(B, s)
    return None


def second():
    """Keep the reproduction tests, let the winners move."""
    results = set()
    for v, a, b, c in product(range(-7, 8), repeat=4):
        raw = extend(v, a, b, c)
        if raw[1] >= raw[2]:
            continue
        g = gcd(*raw)
        s = tuple(x//g for x in raw)
        w = weights(s)
        if 0 in s or 0 in w:
            continue
        require(s)
        u, v = terms(A, s), terms(B, s)
        i, j, k = map(peaks, (s, u, v))
        if len(i) == len(j) == len(k) == 1 and j != k:
            results.add((max(map(abs, s)), s, w, u, v, i[0], j[0], k[0]))
    print(len(results))
    print(sorted({item[-3:] for item in results}))
    # The opening run chose the first six ties in set iteration order.
    return results


def main():
    rows = [z for z in placements(SLIPS)[0] if sorted_runs(z) == sorted_runs(ENVELOPES[0])]
    assert tuple(rows) == ENVELOPES
    for s in (PUBLIC, SHARP, LINEAR):
        print("steps", s, "weights", weights(s), "divide by", -weights(s)[2])
        print("moments", sum(s), moment(s), "peak", peaks(s))
        for z in rows:
            assert distances(z) == SLIPS
            bills = terms(runs(z), s)
            assert sum(bills) == 0 and predict(z, s) == z[2]
            print(" ", z, "charges", bills, "peak", peaks(bills))
        for degree in range(2 if s == LINEAR else 3):
            assert predict(tuple(x**degree for x in range(9)), s) == 2**degree
        assert (predict(tuple(x*x for x in range(9)), s) == 4) == (s != LINEAR)


if __name__ == '__main__':
    main()
