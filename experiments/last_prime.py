"""Full reductions at the four primes of notes/joint-points.md."""
from collections import Counter
from itertools import combinations

from four import BASIS, C, count, plus

PRIMES = (5, 11, 13, 17)
ORIGIN = (None,) * len(PRIMES)


def reduce_point(x, y):
    return tuple((4*x % p, 4*(2*y+x) % p) for p in PRIMES)


def add(left, right):
    return tuple(plus(a, b, p, C) for a, b, p in zip(left, right, PRIMES))


def extend(rows, point):
    """Add all cosets until the first multiple back in the old subgroup."""
    enlarged = rows.copy()
    shift = point
    while shift not in rows:
        enlarged.update(add(row, shift) for row in rows)
        shift = add(shift, point)
    return enlarged


def run():
    print("orders", [count(C, p) for p in PRIMES])
    rows = {ORIGIN}
    for point in BASIS:
        rows = extend(rows, reduce_point(*point))
        print(point, "joint tuples", len(rows))
    for size in range(1, len(PRIMES)):
        for cols in combinations(range(len(PRIMES)), size):
            counts = Counter(tuple(row[i] for i in cols) for row in rows)
            print(tuple(PRIMES[i] for i in cols), len(counts), set(counts.values()))
    return rows


if __name__ == "__main__":
    run()
