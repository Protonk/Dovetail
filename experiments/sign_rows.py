"""Can the same signs pay both bills? See teaching/orthogonality.md."""
from argparse import ArgumentParser
from itertools import combinations, product

import shared_heights as h


def rows(depth):
    """Sylvester's rows, putting the two children of each row together."""
    if depth < 0:
        raise ValueError("negative depth")
    table = [(1,)]
    for _ in range(depth):
        table = [w + tuple(s*x for x in w) for w in table for s in (1, -1)]
    return table


def word(w):
    return "".join("+" if c == 1 else "-" for c in w)


def combine(points, signs):
    if len(points) != len(signs):
        raise ValueError("one sign per point")
    return tuple(sum(c*x for c, x in zip(signs, column)) for column in zip(*points))


def excess(points, signs, heights):
    """Costs before scaling. Each of the six heights has just one value."""
    total = combine(points, signs)
    return h.height(heights, total) - sum(h.height(heights, p) for p in points)


def bounds(points, signs, corners):
    """Extrema using shared heights and then separate ranges for the mixed terms."""
    together = [excess(points, signs, t) for t in corners]
    pairs = [[signs[i]*signs[j]*h.twice_pair(t, points[i], points[j]) for t in corners]
             for i, j in combinations(range(3), 2)]
    return ((min(together), max(together)),
            (sum(map(min, pairs)), sum(map(max, pairs))))


def verdict(interval):
    lo, hi = interval
    return "yes" if hi <= 0 else "no" if lo > 0 else "?"


def triples():
    for scale, points in h.candidates():
        if scale == 64:
            yield points[2][2] // 2, points


def report():
    corners = list(product(*h.height_box(h.gram_line())))
    denominator = h.UNIT * 64**2
    print("excess = signed height minus sum of heights, divided by", denominator)
    print("j | signs | coordinates in u,v,w | exact numerators | millionths | within | separate millionths")
    for j, points in triples():
        for row in rows(2):
            signs = row[:3]
            joint, separate = bounds(points, signs, corners)
            print(j, word(signs), combine(points, signs), joint, h.millionths(joint, denominator),
                  verdict(joint), h.millionths(separate, denominator), sep=" | ")


def split_terms():
    """Coefficients of -2G12, +2G13, -2G23 before dividing by 64 squared."""
    points = dict(triples())[32]
    axes = [tuple(int(i == j) for i in range(6)) for j in range(6)]
    return [tuple(sign*h.twice_pair(t, points[i], points[j]) for t in axes)
            for (i, j), sign in zip(combinations(range(3), 2), (-1, 1, -1))]


def split():
    box = h.height_box(h.gram_line())
    columns = list(zip(*split_terms()))
    shared = sum(max(sum(col)*x for x in ends) for col, ends in zip(columns, box))
    print("32, +-+ | maximum with six shared inputs:", shared)
    print("input | coefficients | width | increase | new upper numerator")
    for name, col, (lo, hi) in zip(("U", "V", "W", "U12", "U13", "U23"), columns, box):
        positive = sum(c for c in col if c > 0)
        negative = -sum(c for c in col if c < 0)
        increase = min(positive, negative)*(hi-lo)
        print(name, col, hi-lo, increase, shared+increase, sep=" | ")


def comparisons(depth, *, interchangeable=False):
    """Yield u, v, u+v, u-v. Reuse a price only if permuting copies preserves it."""
    if depth < 0:
        raise ValueError("negative depth")
    n = 2**depth
    for level in range(depth):
        half = 2**level
        if interchangeable:
            starts = (0,)
            words = [(1,)*half]
            if half > 1:
                words.append((1,)*(half//2) + (-1,)*(half//2))
        else:
            starts = range(0, n, 2*half)
            words = rows(level)
        for start in starts:
            before, after = (0,)*start, (0,)*(n-start-2*half)
            zero = (0,)*half
            for w in words:
                yield (before + w + zero + after, before + zero + w + after,
                       before + w + w + after, before + w + tuple(-x for x in w) + after)


def omitted_cost(x, omitted):
    """A positive definite quadratic form for which only the omitted row works."""
    if len(x) != len(omitted):
        raise ValueError("dimension mismatch")
    return (len(x)+1)*sum(a*a for a in x) - sum(a*b for a,b in zip(x, omitted))**2


def copies():
    print("copies | terminal words | nonzero block shifts | quadrilaterals")
    for depth in range(5):
        table = rows(depth)
        tests = list(comparisons(depth))
        shifts = set(table)
        for test in tests:
            shifts.update(test)
        print(2**depth, len(table), len(shifts), len(tests), sep=" | ")
    four = rows(2)
    print("omitted | budget | costs in order", *map(word, four))
    for omitted in four:
        budget = sum(omitted_cost(tuple(int(i == j) for i in range(4)), omitted)
                     for j in range(4))
        print(word(omitted), "|", budget, "|", *(omitted_cost(w, omitted) for w in four))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--copies", action="store_true", help="count shifts and omit a row")
    modes.add_argument("--split", action="store_true", help="separate just one height at a time")
    args = parser.parse_args()
    if args.copies:
        copies()
    elif args.split:
        split()
    else:
        report()
