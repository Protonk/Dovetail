"""Read an edited list of positive-zero intervals. No producer import.

Example: python3 -B zero_reader.py visible.txt --keep 17=-6
Inputs and hypotheses in reports/zero-editor/README.md.
"""
import argparse
from functools import lru_cache
from itertools import product
from math import isqrt, prod
import sys

from zero_weights import D, F, archimedean, log_box, multiplier, times, witness

N = 234446
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)
SCALE = 10**6


def allowed(p):
    if N % p == 0:
        assert N % (p*p)
        return (-1, 1)
    bound = isqrt(4*p)
    return tuple(range(-bound, bound+1))


def powers(p, a):
    """Logarithmic Euler coefficients, before the multiplier log(p)/q."""
    prev, cur, q = 2, a, p
    while q < 23:
        yield q, cur
        q *= p
        prev, cur = cur, a*cur - (0 if N % p == 0 else p)*prev


@lru_cache(None)
def column(p, a, count):
    lo, hi = [0]*count, [0]*count
    for q, b in powers(p, a):
        for i in range(count):
            l, r = times(b, *multiplier(p, q, i+1))
            lo[i] += l
            hi[i] += r
    return tuple(lo), tuple(hi)


def validate(starts, scale=SCALE):
    if any(type(k) is not int or k <= 0 or k >= 80*scale
           for k in starts) or len(set(starts)) != len(starts):
        raise ValueError("Supply distinct positive bin starts below height 80.")


class Board:
    """Every test is a necessary interval inequality under GRH."""

    def __init__(self, count=49):
        if count not in range(45, 50):
            raise ValueError("Use 45 to 49 modes.")
        assert D < log_box(2)[0] and D + F(count, 20) < log_box(23)[0]
        self.count = count
        self.rows = range(count)
        self.zero = (0,)*count
        _, upper = archimedean(N, 0)
        costs = [archimedean(N, F(i+1, 20)) for i in self.rows]
        self.floor = tuple(l-upper for l, r in costs)
        self.ceiling = tuple(upper+r for l, r in costs)

    def bounds(self, starts, scale=SCALE):
        """From lower sums for + and - get an interval for each prime sum."""
        validate(starts, scale)
        lo, hi = list(self.floor), list(self.ceiling)
        for k in starts:
            plus, minus = witness(k, scale, self.count)
            for i in self.rows:
                lo[i] += minus[i]
                hi[i] -= plus[i]
        return tuple(lo), tuple(hi)

    def marginals(self, vector, bounds):
        """Signed slack in both inequalities. A negative integer excludes."""
        if len(vector) != len(PRIMES):
            raise ValueError("A vector has eight entries.")
        lo, hi = bounds
        left, right = [-x for x in lo], list(hi)
        for p, a in zip(PRIMES, vector):
            if a not in allowed(p):
                raise ValueError("Trace outside the initial domain.")
            l, r = column(p, a, self.count)
            for i in self.rows:
                left[i] += r[i]
                right[i] -= l[i]
        return tuple(left), tuple(right)

    def groups(self, bounds, keep=None):
        """Partition the surviving vectors into disjoint Cartesian products.

        Terminate a branch as soon as all choices fail some row, or every
        choice passes every row. Suffix extrema use each prime with all its
        powers together. The only rounding here was done before enumeration.
        """
        keep = {} if keep is None else keep
        if any(p not in PRIMES or a not in allowed(p) for p, a in keep.items()):
            raise ValueError("Invalid disclosed prime or trace.")
        axes = tuple((keep[p],) if p in keep else allowed(p) for p in PRIMES)
        rows = self.rows
        columns = [{a: column(p, a, self.count) for a in domain}
                   for p, domain in zip(PRIMES, axes)]
        suffix = [(self.zero,)*4]
        for cols in reversed(columns):
            prev = suffix[-1]
            suffix.append(tuple(
                tuple(prev[k][i] + op(c[side][i] for c in cols.values()) for i in rows)
                for k, (op, side) in enumerate(((min, 0), (max, 0), (min, 1), (max, 1)))))
        suffix.reverse()
        lo, hi = bounds

        def visit(prefix, left, right):
            j = len(prefix)
            smallest_l, largest_l, smallest_r, largest_r = suffix[j]
            all_pass = True
            for i in rows:
                if left[i]+smallest_l[i] > hi[i] or right[i]+largest_r[i] < lo[i]:
                    return
                if left[i]+largest_l[i] > hi[i] or right[i]+smallest_r[i] < lo[i]:
                    all_pass = False
            if all_pass:
                yield prefix+axes[j:]
                return
            for a, (l, r) in columns[j].items():
                yield from visit(prefix+((a,),),
                                 tuple(left[i]+l[i] for i in rows),
                                 tuple(right[i]+r[i] for i in rows))
        yield from visit((), self.zero, self.zero)


def total(groups):
    return sum(prod(map(len, group)) for group in groups)


def vectors(groups):
    for group in groups:
        yield from product(*group)


def projections(groups):
    return [tuple(sorted({a for group in groups for a in group[i]}))
            for i in range(len(PRIMES))]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=argparse.FileType("r"), nargs="?", default=sys.stdin,
                        help="one integer k per bin (k,k+1)/10^6, default stdin")
    parser.add_argument("--keep", action="append", default=[], metavar="P=A",
                        help="optional disclosed trace, repeatable")
    parser.add_argument("--modes", type=int, default=49, choices=range(45, 50))
    args = parser.parse_args()
    try:
        starts = [int(k) for k in args.packet.read().split()]
        hints = [tuple(map(int, arg.split("="))) for arg in args.keep]
        keep = dict(hints)
        if len(keep) != len(hints):
            raise ValueError("A prime was disclosed twice.")
        board = Board(args.modes)
        groups = list(board.groups(board.bounds(starts), keep))
    except ValueError as error:
        parser.error(str(error))
    size = total(groups)
    print("N", N, "GRH, positive witnesses", len(starts), "modes", args.modes,
          "disclosures", len(keep))
    print("primes", *PRIMES)
    print("joint survivors", size)
    if not size:
        sys.exit("Inconsistent data or assumptions.")
    if size <= 12:
        for v in sorted(vectors(groups)):
            print(*v)
    else:
        for p, values in zip(PRIMES, projections(groups)):
            print("at", p, *values)


if __name__ == "__main__":
    main()
