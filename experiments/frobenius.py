"""Example 1.5 in the pinned rank paper, on Stein's curve at 13 and 19.

Use (a,b) for a+b*t with t^2=d a nonsquare modulo p. Work on the
original equation, completing the square to enumerate points.
"""
from collections import defaultdict
from itertools import product
from math import isqrt
from which_ten import points


def graph(p):
    d = next(z for z in range(2, p) if pow(z, (p-1)//2, p) == p-1)
    field = list(product(range(p), repeat=2))

    def times(x, y):
        a, b = x
        c, e = y
        return (a*c+d*b*e) % p, (a*e+b*c) % p

    def conjugate(x):
        a, b = x
        return a, -b % p

    squares = defaultdict(list)
    for v in field:
        squares[times(v, v)].append(v)
    # (2y+x)^2 = 4x^3 - 3x^2 - 316x + 1156.
    yield None, None
    for x in field:
        x2 = times(x, x)
        x3 = times(x, x2)
        rhs = tuple((4*a-3*b-316*c+k) % p for a, b, c, k in zip(x3, x2, x, (1156, 0)))
        for v in squares[rhs]:
            y = tuple((a-b)*pow(2, -1, p) % p for a, b in zip(v, x))
            yield (x, y), (conjugate(x), conjugate(y))


def count(p):
    pairs = dict(graph(p))
    assert all(pairs[y] == x for x, y in pairs.items())
    fixed = {x for x, y in pairs.items() if x == y}
    assert fixed == {None} | {((a, 0), (b, 0)) for a, b in points(p) - {None}}
    assert next((x for x, y in pairs.items() if x != y), None) is not None
    a = 1+p-len(fixed)
    assert abs(a) <= isqrt(4*p)
    assert 1+p*p-len(pairs) == a*a-2*p
    return len(fixed), len(pairs), a, a*a-2*p


if __name__ == '__main__':
    print('p   fixed F, fixed F², trace F, trace F²')
    for p in (13, 19):
        print(p, count(p))
