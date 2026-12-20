"""Exact edge tests for trace-zero shifts. Coordinates are integer exponents.

In one translate of the log-prime lattice, a tuple v encodes sum v_i log p_i.
Distinct tuples are distinct origins by unique factorization.
"""
from collections import Counter
from itertools import product
from which_ten import points


def defects(weights, axis):
    """Hold all other exponents fixed. Compare even and odd mass on this line."""
    result = Counter()
    for v, w in weights.items():
        key = v[:axis] + v[axis+1:]
        result[key] += -w if v[axis] % 2 else w
    return {k: n for k, n in result.items() if n}


def parity(weights):
    mass = Counter()
    for v, w in weights.items():
        mass[tuple(i % 2 for i in v)] += w
    return mass


def cube(m):
    return dict.fromkeys(product((0, 1), repeat=m), 1)


def clip(a, x):
    return min(a, max(-a, x))


def adjacent(x, y, a, b):
    """Sum the two adjacent products with endpoint clipping radii a,b."""
    return clip(a, x)*clip(b, y) + clip(a, y)*clip(b, -x)


if __name__ == '__main__':
    for p in (59, 101):
        print('prime', p, 'points', len(points(p)), 'trace', p+1-len(points(p)))
    for weights in (cube(2), {(0, 0): 1, (1, 1): 1}):
        print('origins', list(weights), 'defects', [defects(weights, i) for i in range(2)])
    print('same clipping', adjacent(1, 2, 1, 1), 'different clipping', adjacent(1, 2, 1, 2))
