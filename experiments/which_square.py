"""Which Ten? §13. What can be read before the first instruction?

All observations are at level 16. The arithmetic inputs and the coordinates
of a lift are those of return_entry. See reports/fable-06/inputs.md.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

import exchange_walk as ex
import return_entry as entry
from twist_directions import dot, rows

B, A = ex.SECOND, ex.FIRST
X, Y = entry.X4, A[0]  # fixed origins for comparing different journeys
L, P2 = 13, 2
PLACES = (613, 1193, 1321, 263)
ZERO = (0, 0, 0, 0)


def neg(z):
    return entry.minus(4, ZERO, z)


@lru_cache(None)
def mark(z, prime, signed=False):
    """A bit of difference from a fixed origin on this row.

    Where doubling gives H, the two values have one abscissa. The
    unsigned mark is constant there. Origins never follow the walker.
    """
    origin, base = (X, L) if z in B else (Y, L ^ P2)
    ((_, row),) = rows(prime)
    if dot(row, base) and not signed:
        return None  # one constant abscissa on this row
    return dot(row, ex.label(entry.minus(4, z, origin)))


def before(z):
    return mark(z, 613), mark(z, 1193), mark(z, 751, signed=True)


def square(x, y, z):
    return frozenset(ex.walk(x, y, z, "TTT"))


def fibres(keys):
    return dict(sorted(Counter(len(bucket) for bucket in keys.values()).items()))


def trials():
    # For fixed instructions, compare the two ways of learning a square.
    orbits, bits, unsigned = defaultdict(set), defaultdict(set), defaultdict(set)
    odd, together = defaultdict(set), defaultdict(set)
    for start in B:
        orbit = square(X, Y, start)
        orbits[orbit].add(start)
        bits[before(start)].add(start)
        unsigned[tuple(mark(start, p) for p in (613, 1193, 751))].add(start)
        for word in product("TR", repeat=5):
            path = ex.walk(X, Y, start, word)
            marks = tuple(mark(z, 263) for z in path[1::2])
            odd[marks].add(path)
            together[before(start), marks].add(path)
    print("histograms: number of possibilities -> number of distinct records")
    print("starts per square", fibres(orbits))
    print("starts per 613,1193,751 record", fibres(bits))
    print("cover the ordinate at 751", fibres(unsigned))
    print("journeys per 263 record", fibres(odd))
    print("journeys per combined record", fibres(together))

    # Any choice of references has one of the 16 differences y-x.
    # Taking x=X and varying y runs through these exactly once.
    thin, both, known = defaultdict(set), defaultdict(set), defaultdict(set)
    for y, start in product(A, B):
        d = entry.minus(4, y, X)
        for word in product("TR", repeat=4):
            path = ex.walk(X, y, start, word)
            record = tuple(tuple(mark(z, p) for p in PLACES) for z in path)
            sparse = record[0][:3] + (record[1][3],)
            thin[sparse].add(path[:2])
            both[record].add(path)
            known[d, record].add(path)
    print("hidden difference, four marks on pp.50-51, first pairs", fibres(thin))
    print("hidden difference, four primes at every visit, journeys", fibres(both))
    print("known difference, four primes at every visit, journeys", fibres(known))


if __name__ == "__main__":
    trials()
