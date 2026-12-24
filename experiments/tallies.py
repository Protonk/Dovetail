"""Finite audits for the two books, pooled colour totals and closed torus boards."""
from collections import Counter
from dataclasses import dataclass
from types import MappingProxyType
from fractions import Fraction as F
from itertools import product
from math import ceil, floor


def _check_weights(weights):
    if any(type(w) is not int or w <= 0 for w in weights.values()):
        raise ValueError("repetition counts must be positive integers")
    if len(set(weights.values())) != len(weights):
        raise ValueError("each target needs a distinct weight")


@dataclass(frozen=True)
class Books:
    """Both differences and the original weights from a single pass."""
    ordinary: MappingProxyType
    weighted: MappingProxyType
    weights: MappingProxyType

    def __init__(self, trials, weights):
        weights = dict(weights)
        _check_weights(weights)
        labels = {(type(t), t) for t in weights}
        e, f = Counter(), Counter()
        for x, y in trials:
            if (type(x), x) not in labels or (type(y), y) not in labels:
                raise ValueError("missing label or wrong label type")
            e[y] += 1
            e[x] -= 1
            f[y] += weights[x]
            f[x] -= weights[x]
        for name, column in (("ordinary", e), ("weighted", f), ("weights", weights)):
            object.__setattr__(self, name, MappingProxyType(dict(column)))


def score(books):
    """The signed differences must come from the same trials."""
    if type(books) is not Books:
        raise TypeError("expected a single pair of books")
    return sum(w*w*books.ordinary.get(t, 0) - 2*w*books.weighted.get(t, 0)
               for t, w in books.weights.items())


def pin_trials():
    """Both tickets for each of the ten possible departures at station 82."""
    for j, side in product(range(-4, 6), (-1, 1)):
        count = 88-12*j
        yield count, 82 + side*abs(count-82)


def _grey_fraction(p):
    p = F(p)
    if not 0 <= p <= 1:
        raise ValueError("grey fraction outside [0,1]")
    return p


def best_rows(p):
    """Ticket fractions (white, grey, black) on AB and A, respectively."""
    p = _grey_fraction(p)
    return (1/(1+p), p/(1+p), 0), (0, (1-p)/(2-p), 1/(2-p))


def best_match(p):
    p = _grey_fraction(p)
    return F(5, 9) + 2*(2*p-1)**2/(9*(1+p)*(2-p))


def pooled(p, ab, only_a):
    """Output fractions and match fraction for a given pair of rows."""
    p = _grey_fraction(p)
    ab, only_a = tuple(map(F, ab)), tuple(map(F, only_a))
    if any(sum(row) != 1 or min(row) < 0 for row in (ab, only_a)):
        raise ValueError("each row must give nonnegative fractions summing to one")
    a, b, _ = ab
    _, y, z = only_a
    columns = tuple(((1+p)*u+(2-p)*v)/3 for u, v in zip(ab, only_a))
    return columns, (a+p*b+(1-p)*y+z)/3


def small_boards():
    """Equal areas. Each board is the set of indices of closed wet squares."""
    cells = set(product(range(4), repeat=2))
    row = cells - {(i, 1) for i in range(4)}
    isolated = cells - set(product((0, 2), repeat=2))
    return row, isolated


def phase_board(m, p):
    """The m^3 by m^3 board. Test closed interval intersection in integers."""
    p = F(p)
    if type(m) is not int or m < 1 or not 0 <= p <= 1:
        raise ValueError("need a positive integer m and a fraction in [0,1]")
    n = m**3
    # On [i/n,(i+1)/n], take distance to Z in units of 1/(2n).
    # The cap n handles a half-integer in the interior when n is odd.
    bounds = []
    for i in range(n):
        d = 2*min(i, n-1-i)
        bounds.append((d*d, min(d+2, n)**2))
    den = 4*m**4  # after multiplying the squared distances by m^2
    allowance = den*p.numerator // p.denominator
    wet = set()
    for i, (lo, hi) in enumerate(bounds):
        for j, (other_lo, other_hi) in enumerate(bounds):
            # Only the greatest integer phase k <= max needs checking.
            k = (hi+other_hi)//den
            if lo+other_lo <= k*den + allowance:
                wet.add((i, j))
    return wet


def wet_fraction(n, wet, start, finish, lines=True):
    """Rational endpoints on the lifted plane, with time proportional to distance.

    Split at every grid crossing. A coordinate constant on a line belongs to
    both adjacent closed cells, or to neither when grid lines are erased.
    """
    if type(n) is not int or n < 1 or len(start) != 2 or len(finish) != 2:
        raise ValueError("need a nonempty grid and a segment of positive length")
    coords = [(n*F(a), n*F(b)) for a, b in zip(start, finish)]
    if all(a == b for a, b in coords):
        raise ValueError("need a segment of positive length")
    times = {F(0), F(1)}
    for a, b in coords:
        for k in range(floor(min(a, b))+1, ceil(max(a, b))):
            times.add((k-a)/(b-a))

    def cells(x):
        k = floor(x) % n
        if x.denominator == 1:
            return ((k-1) % n, k) if lines else ()
        return (k,)

    cuts = sorted(times)
    total = F(0)
    for left, right in zip(cuts, cuts[1:]):
        t = (left+right)/2
        xs, ys = (cells(a+(b-a)*t) for a, b in coords)
        if any(cell in wet for cell in product(xs, ys)):
            total += right-left
    return total


def run():
    four = [(12*v, 12*u) for u, v in product((1, 2), repeat=2)]
    weights = {12: 1, 24: 2}
    books = Books(four, weights)
    print("Four files, columns 12 and 24")
    print("Ordinary", tuple(books.ordinary[t] for t in weights), "weighted",
          tuple(books.weighted[t] for t in weights), "errors", score(books))
    pins = tuple(pin_trials())
    weights = {t: (t-28)//12+1 for t, _ in pins}
    books = Books(pins, weights)
    print("Station 82, squared loss on ten labels", score(books))
    sides = [(x > 82, y > 82) for x, y in pins]
    weights = {False: 1, True: 2}
    books = Books(sides, weights)
    print("Side errors", score(books), "in", len(sides), "trials")
    for p in (0, F(1, 4), F(1, 2), F(3, 4), 1):
        _, matches = pooled(p, *best_rows(p))
        print("Grey fraction", p, "best match", matches)
    row, isolated = small_boards()
    start, finish = (0, F(3, 8)), (F(1, 2), F(3, 8))
    print("Four by four, same horizontal trip",
          *(wet_fraction(4, board, start, finish) for board in (row, isolated)))
    start, finish = (0, 0), (F(1, 2), 0)
    print("Isolated board, along a seam, kept and erased",
          *(wet_fraction(4, isolated, start, finish, keep) for keep in (True, False)))
    m = 5
    board = phase_board(m, F(1, 2))
    print("Phase board m=5, p=1/2, wet cells", len(board), "of", m**6)
    print("Closed diagonal trip", wet_fraction(m**3, board, (0, 0), (1, 1)))


if __name__ == "__main__":
    run()
