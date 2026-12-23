"""Complete circular arrangement, including both ends of every arc.

A pair (n,k) means n*z+k turns. No observed floor is guessed from a
floating point approximation. The integer certificate bounds every
comparison, with structural equality handled separately.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cmp_to_key, lru_cache

A, B = 7, 24
END = A+2*B
E, D = (7, -2), (-24, 7)


def bracket():
    # floor(10^5 log2(3/2)) from the size of one integer
    q = 100000
    n = (3**q).bit_length()-1-q
    lo, hi = 2-F(q, n), 2-F(q, n+1)
    assert F(9, 31) < lo < hi < F(7, 24)
    return lo, hi


LO, HI = bracket()


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


@lru_cache(None)
def sign(v):
    n, k = v
    lo, hi = sorted((n*LO+k, n*HI+k))
    if lo > 0:
        return 1
    if hi < 0:
        return -1
    if n == k == 0:
        return 0
    raise ValueError(f'unresolved sign at {v} in [{lo},{hi}]')


def order(a, b):
    return sign(sub(a, b))


@lru_cache(None)
def phase(j):
    t, u = j*LO, j*HI
    k = t//1
    if k != u//1:
        raise ValueError(f'unresolved floor at {j}')
    return j, -k


def gap_file(n):
    points = sorted((phase(i) for i in range(n)), key=cmp_to_key(order))
    return Counter(sub(y, x) for x, y in zip(points, points[1:]+[(0, 1)]))


def record(cut, n):
    """cut is -i*z modulo 1. '=' means taut, '+' slack, '.' short.

    The second word is on the open cell immediately clockwise of the
    cut. Crossing phase zero leaves the string short on both sides of
    the comparison between the point and its clockwise neighbour.
    """
    start = (-E[0], 1-E[1])
    word = ''.join('.=+'[1+order(phase(j-cut), start)] for j in range(n))
    return word, word.replace('=', '+')


def first(word, strict):
    return next((j for j, c in enumerate(word, 1)
                 if c == '+' or (not strict and c == '=')), None)


def arrangement(n):
    # All cuts occur at phase zero or at phase 1-e.
    ids = set(range(n)) | set(range(A, A+n))
    edges = sorted(((phase(-i), i) for i in ids), key=cmp_to_key(lambda x, y: order(x[0], y[0])))
    for ((x, i), (y, _)) in zip(edges, edges[1:]+[((0, 1), None)]):
        yield i, sub(y, x), *record(i, n)


def totals(cells, m, strict):
    """Unreached arc length and list of unreached boundary points."""
    n = k = 0
    missing = []
    for i, (a, b), point, arc in cells:
        if first(arc[:m], strict) is None:
            n, k = n+a, k+b
        if first(point[:m], strict) is None:
            missing.append(i)
    return (n, k), sorted(missing)


def run():
    print('z bracket', LO, HI)
    print('turns (n,k) = n*z+k. e', E, 'd', D)
    for n in (30, 31, 54, 55):
        print('gap counts at', n, sorted(gap_file(n).items()))
    cells = list(arrangement(END))
    print('Horizon, missed length on both, number of unvisited cuts (taut accepted, slack required)')
    for m in range(1, END+1):
        dry, left = totals(cells, m, False)
        other, right = totals(cells, m, True)
        assert dry == other
        print(m, dry, len(left), len(right))
    print('Index i at {-i*z}, following width, record on point and following open cell')
    print('Taut =   Slack +   Short .   Initial placement counts once.')
    for i, width, point, arc in cells:
        print(i, width, point, arc)


if __name__ == '__main__':
    run()
