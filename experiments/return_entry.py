"""Which Ten? §13. Separate an entry in S_n from its local replies.

The coordinates K,T,Z,X use the paper's Kummer sequences and descent.
Z is any lift of the label P_2 through four. See reports/return.
No choice of representatives of the actual covers is computed here.
"""
import argparse
from itertools import product

import which_ten as w
from twist_directions import cubic, rows


def plus(n, x, y):
    return tuple((a + b) % m for a, b, m in zip(x, y, (2**n, 2**n, 4, 4)))


def minus(n, x, y):
    return plus(n, x, tuple(-b for b in y))


def include(x):
    k, t, u, v = x
    return (2*k, 2*t, u, v)


def project(z):
    k, t, u, v = z
    return (k % 8, t % 8, 2*u % 4, 2*v % 4)


def entries(n):
    if n not in (3, 4):
        raise ValueError("Use the tests through 8 and 16")
    for k, t, u, v in product(range(2**n), range(2**n), range(4), range(4)):
        if (n == 3 and u % 2 == 0 and v == 2) or (n == 4 and v % 2 == 1):
            yield (k, t, u, v)


A = (0, 0, 2, 2)  # Delta_3
B = (0, 0, 0, 2)  # 2 X_3
X4 = (0, 0, 0, 1)


def carry(e, fixed=X4):
    return minus(4, fixed, include(e))


def exchange(u, v, start=None):
    """Two moves taking u to v. Keep the moves fixed when varying the start."""
    step = minus(4, v, u)
    total = plus(4, u, v)
    if start is None:
        start = u
    add, reflect = [start], [start]
    for _ in range(4):
        add.append(plus(4, add[-1], step))
        reflect.append(minus(4, total, reflect[-1]))
    return add, reflect


def search():
    # Use the original model where d is a square. Transport to the twist
    # only for printing, independently of the primed addition in the tests.
    d = 118081
    for q in range(3, 500, 2):
        if not w.prime(q) or (234446*d) % q == 0:
            continue
        root = next((r for r in range(q) if r*r % q == d % q), None)
        if root is None or sum(w.poly(w.H, x) % q == 0 for x in range(q)) != 1:
            continue
        def twist(point):
            if point is None:
                return None
            x, y = point
            a, b = 4*d*x % q, d*root*(8*y+4*x) % q
            assert (b*b - cubic(a, d)) % q == 0
            return a, b
        pts = w.points(q)
        P = tuple(c % q for c in w.P[1])
        eight = w.times(q, 8, P)
        image = {w.times(q, 16, z) for z in pts}
        yield q, root, len(pts), twist(P), twist(eight), len(image), eight in image
        if eight not in image:
            return


def candidates():
    """Good one-root primes with room for order 16."""
    d = 118081
    for q in range(3, 5000, 2):
        if not w.prime(q) or (234446*d) % q == 0 or len(rows(q)) != 1:
            continue
        ((root, mask),) = rows(q)
        squares = {x*x % q for x in range(q)}
        size = 1 + sum(1 if y2 == 0 else 2 if y2 in squares else 0
                       for y2 in (cubic(x, d) % q for x in range(q)))
        if size % 16:
            continue
        yield q, size, root, mask, d % q in squares


def detections():
    """Repeat the search without assuming a square root of d."""
    seen = {}
    for q, size, root, mask, split in candidates():
        bit = (mask >> 1) & 1
        print(q, "order", size, "theta", root, "bit", bit, "square", split)
        if bit:
            seen.setdefault(split, q)
            if len(seen) == 2:
                break
    print(seen)


def first():
    early, late = set(entries(3)), set(entries(4))
    carried = {carry(e) for e in early}
    print("through 8, through 16, carried, matching carried",
          len(early), len(late), len(carried), len(carried & late))
    print("continued", sorted(e for e in early if project(carry(e)) == e))
    stages = [early]
    for _ in range(3):
        stages.append({project(carry(e)) for e in stages[-1]})
    print("project after carrying", [len(s) for s in stages], sorted(stages[-1]))
    print("possible sources with unpublished offset",
          sum(plus(4, X4, include(e)) in late for e in early))
    left = sorted(z for z in late if project(z) == A)
    right = sorted(z for z in late if project(z) == B)
    print("lifts", len(left), len(right))
    add, reflect = exchange(left[0], X4)
    print("translate", add)
    print("reflect", reflect)
    print("all second differences",
          sorted({minus(4, exchange(u, v)[0][2], u) for u in left for v in right}))
    print("q, sqrt(d), order, N, 8N, size of 16G, 8N in 16G")
    for case in search():
        print(*case)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--next", action="store_true", help="allow nonsquare d")
    if parser.parse_args().next:
        detections()
    else:
        first()
