"""Finite changes of record. See reports/through for the arithmetic hypotheses."""
from collections import Counter
from itertools import product

from companions import count, plus
from row import CUBIC, POINTS
from three_fours import v

if not __debug__:
    raise RuntimeError("Run without -O")


def g(row, t):
    a, b, c = row
    return (a+b*t+c*t*t) % 125


def digits(row):
    xs = g(row, 25), g(row, 15)
    assert all(x % 25 == 0 for x in xs)
    return tuple(x//25 for x in xs)


def change(row):
    """On v(a)=2 the reflected average has these reduced coefficients."""
    a, b, c = row
    assert v(a) == 2 and b % 5 == 0
    return a, 0, c


def records():
    all_rows = list(product(range(0, 125, 5), range(0, 25, 5), range(1, 5)))
    old = [x for x in all_rows if g(x, 5) == g(x, 10) == 0]
    new = [x for x in all_rows if v(g(x, 25)) == 2]
    image = list(map(change, old))
    reflected = [x for x in new if change(x) == x]
    assert len(all_rows) == 500 and set(old) <= set(new)
    assert set(old).isdisjoint(reflected)
    assert all(g(x, 25) == g(change(x), 25) for x in new)
    assert all(v(g(x, t)) == 2 for x in image for t in (5, 10, 15, 20))
    assert set(image) == {x for x in reflected if (digits(x)[1]-3*digits(x)[0]) % 5 == 0}
    for name, rows in (("old", old), ("only v25", new), ("image", image),
                       ("reflected v25", reflected), ("twice at c=1", old+[x for x in old if x[2] == 1])):
        law = Counter(map(digits, rows))
        print(name, "total", len(rows), "joint", sorted(law.items()))
        print("equal", sum(n for (d, e), n in law.items() if d == e),
              "marginal", sorted(Counter(digits(x)[0] for x in rows).items()))
    return old, new, image, reflected


def mul(n, point, p):
    result = None
    for _ in range(n):
        result = plus(result, point, p, CUBIC)
    return result


def kernels():
    for p in (5, 29):
        size = count(CUBIC, p)
        assert size % 5 == 0 and size % 25
        a, b = [mul(size//5, (4*x % p, 4*(2*y+x) % p), p) for x, y in POINTS]
        kernel = {(i, j) for i, j in product(range(5), repeat=2)
                  if plus(mul(i, a, p), mul(j, b, p), p, CUBIC) is None}
        print("prime", p, "order", size, "images", a, b, "kernel", sorted(kernel))
        yield kernel


def index(m, n, r, k):
    return 2*(min(k, m+n+r)-min(k, m+n))


def layers():
    first, second = kernels()
    assert first & second == {(0, 0)}
    for m in range(3):
        for n, r in product(range(3), (1, 2)):
            # One factor of each square. Use multiplication and reduction.
            lo, hi = 5**(m+n), 5**(m+n+r)
            here, there = range(lo), range(hi)
            assert {5**r*x for x in here} == {5**r*x % hi for x in there}
            assert {x % lo for x in there} == set(here)
            assert {x for x in there if x % lo == 0} == {x for x in there if 5**r*x % hi == 0}
            assert index(m, n, r, n+r+2) == 2*r
        print("m", m, "log indices at k=1,2,3", *(index(m, 0, 1, k) for k in range(1, 4)),
              "image dimensions", *(2+2*int(k <= m) for k in (1, 2)))


def run():
    records()
    layers()


if __name__ == "__main__":
    run()
