"""Envelope strips are taken on visits. Interior changes occupy the gaps."""
from itertools import product
from fractions import Fraction as F

from run_distances import ENVELOPES, charge, runs, sorted_runs
from turnpike import SLIPS, placements, histogram, word


def diary(z):
    return ''.join(str(1-i % 2)*d for i, d in enumerate(runs(z)))


def changes(p):
    return ''.join(str(int(x != y)) for x, y in zip(p, p[1:]))


def key(p, reverse, exchange):
    options = [p, p[::-1]] if reverse else [p]
    if exchange:
        options += [v.translate(str.maketrans("01", "10")) for v in options]
    return min(options)


def first(a, b, reverse, exchange):
    if len(a) != len(b):
        raise ValueError("compare equal lengths")
    for j in range(1, len(a)+1):
        def canonical(p):
            return key(p, reverse, exchange)
        if histogram(a, j, canonical) != histogram(b, j, canonical):
            return j
    return None


def stretch(text, a):
    return ''.join(p*a for p in text)


def share(d):
    return 1-F(1, 16**d)


def main():
    lines = [z for z in placements(SLIPS)[0] if sorted_runs(z) == ((1, 1, 2, 5), (1, 2, 2, 3))]
    assert tuple(lines) == ENVELOPES
    a, b = map(diary, lines)
    for z in lines:
        v = changes(diary(z))
        assert v == word(z)[1:-1]
        print(diary(z), v, charge(z))
    for r, e, pattern in [(0, 0, '0010'), (1, 0, '01001'),
                          (0, 1, '001100'), (1, 1, '001100')]:
        k = first(a, b, r, e)
        counts = [histogram(z, k, lambda p: key(p, r, e))[pattern] for z in (a, b)]
        print("reverse", r, "exchange", e, "first", k, pattern, counts)
    for d in (1, 2, 3, 7):
        print("stretch", d, "widths", [first(stretch(a, d), stretch(b, d), r, e)
                                       for e, r in product([0, 1], repeat=2)])
    print("last gap", share(17)-share(16), "tie", (share(17)+share(16))/2)


if __name__ == '__main__':
    main()
