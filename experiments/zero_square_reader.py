"""Read only the supplied bins and optional traces under the assumptions of §18.

The nine preselected squares are public tests. Only the reader, the weight
enclosures and this file are needed. A survivor need not be realizable.
The time for a very short packet can be large. Enumeration is streamed.
"""
import argparse
import sys
from fractions import Fraction
from functools import lru_cache
from typing import NamedTuple

from zero_reader import Board, N, SCALE, validate, vectors
from zero_weights import TRIG, UNIT, archimedean, box, product, trig, waves, witness

MODES = 49


@lru_cache(None)
def debit(k):
    """Common mass floor in 10^-12 units. Check every old debit against it."""
    validate((k,))
    t = Fraction(2*k+1, 2*SCALE)
    left, right = trig(t/9, True)
    # Sine is 1-Lipschitz. Use the far end in the positive denominator.
    radius = -(-TRIG // (18*SCALE))
    mag = Fraction(max(0, left-radius, -right-radius), TRIG)
    weight = (2*UNIT*mag**6 / Fraction(k+1, 9*SCALE)**4) // 1
    plus, minus = witness(k, SCALE, MODES)
    for j, (lo, hi) in enumerate(waves(t, MODES), 1):
        # Phase error j/(40*SCALE). Cosine is 1-Lipschitz.
        eps = -(-TRIG*j // (40*SCALE))
        assert 0 <= plus[j-1]*TRIG <= weight*max(0, TRIG+lo-eps)
        assert 0 <= minus[j-1]*TRIG <= weight*max(0, TRIG-hi-eps)
    return weight


def slacks(board, row, bounds):
    """Use indices +j and -j for the original upper slacks. Zero is unused."""
    minus, plus = board.marginals(row, bounds)
    return (0,) + plus + minus[::-1]


# Each pair gives the reflection sign and first 25 entries of a vector.
SHORT = (
    (-1, (
        -14893, -6020, -7106, -10483, -20193, -22772, -19472, -20531,
        -23638, -23931, -22995, -18259, -15096, -11011, -6713, -3033,
        1319, 5284, 8511, 9640, 9434, 9250, 7802, 4921,
        1681,
    )),
    (1, (
        17749, 12060, 12904, 15780, 21929, 25105, 22752, 19997,
        17420, 13255, 8694, 3126, -3232, -9311, -13654, -16042,
        -17063, -16249, -13523, -9842, -5138, -210, 3721, 6720,
        8337,
    )),
    (1, (
        4828, 7711, 9634, 11786, 15299, 19138, 21616, 22831,
        23149, 22452, 20978, 18551, 14998, 10660, 6102, 1778,
        -2062, -5257, -7798, -9737, -11000, -11710, -12107, -12261,
        -12289,
    )),
    (-1, (
        28791, 14455, 11001, 13284, 21542, 21849, 13033, 6346,
        1891, -2579, -5056, -9195, -11727, -11369, -7763, -1630,
        5134, 11152, 15742, 19512, 21445, 20364, 16549, 10964,
        3891,
    )),
)

LONG = (
    (1, (
        29973, 35468, 36863, 28099, 20907, 14515, 6324, 2187,
        1466, 35, -281, -209, -183, -310, -108, 189,
        -139, -241, 87, -190, -51, 184, -224, -149,
        36,
    )),
    (-1, (
        -58485, -17418, 3923, 29380, 7911, -899, 7984, 3051,
        -8289, -4328, -1223, 10223, -720, -3280, -1753, -1855,
        865, 1709, 3212, -602, -5070, -446, 2372, 1745,
        949,
    )),
    (1, (
        -18064, -37610, -41893, -25873, -5532, 7151, 14893, 16982,
        9464, -884, -5681, -540, 5363, 4766, 557, -3074,
        -3632, -1020, 2370, 3972, 1069, -2388, -2119, 616,
        3367,
    )),
    (-1, (
        -25024, -32606, -30273, -6453, 12133, 23657, 27342, 18977,
        251, -13065, -16704, -5689, -214, 3056, 2116, -650,
        -2561, -2670, 298, 2621, 1232, 778, 1630, 3461,
        2022,
    )),
    (-1, (
        -17295, -32556, -39205, -34532, -24776, -15421, -7274, -2160,
        -656, -406, -258, 417, 478, 241, 12, -365,
        -257, 302, 451, 12, -355, -367, 81, 468,
        255,
    )),
)


class Bin(NamedTuple):
    weight: int          # Lower mass valid across the whole bin.
    cosine: tuple        # cos(j theta) at the midpoint, in TRIG units.
    sine: tuple          # sin(j theta) at the midpoint, in TRIG units.
    moments: tuple       # Full midpoint mass times cos(j theta), in UNIT units.


def cosine_coeff(sign, half):
    """Expand |sum h_i z^i|^2 as a constant and cosine coefficients."""
    if sign not in (-1, 1) or 2*len(half) != MODES+1:
        raise ValueError("Expected a reflection sign and 25 coefficients.")
    h = tuple(half) + tuple(sign*x for x in reversed(half))
    return (sum(x*x for x in h),) + tuple(
        2*sum(x*y for x, y in zip(h, h[j:])) for j in range(1, MODES+1))


@lru_cache(None)
def atom(k):
    """Separate the full midpoint contribution from the whole-bin floor."""
    weight = debit(k)
    mid = Fraction(2*k+1, 2*SCALE)
    cosine = ((TRIG, TRIG),) + tuple(waves(mid, MODES))
    sine = [(0, 0), trig(mid/20, True)]
    while len(sine) <= MODES:
        lo, hi = product(cosine[1], sine[-1])
        sine.append((2*lo-sine[-2][1], 2*hi-sine[-2][0]))

    # The midpoint obstruction needs full weight, even on later sine lobes.
    lo, hi = trig(mid/9, True)
    magnitudes = (max(0, lo, -hi), max(-lo, hi))
    ml, mh = box(*(2*Fraction(z, TRIG)**6/(mid/9)**4 for z in magnitudes))
    assert 0 <= weight <= mh
    moments = []
    for left, right in cosine:
        vals = (ml*left, mh*left, ml*right, mh*right)
        moments.append((min(vals)//TRIG, -(-max(vals)//TRIG)))
    return Bin(weight, cosine, tuple(sine), tuple(moments))


def charge(coeff, site):
    """Lower bound on one pair's debit for a square over the entire bin."""
    if len(coeff) != MODES+1:
        raise ValueError("Expected coefficients through degree 49.")
    at = sum(min(z*l, z*r) for z, (l, r) in zip(coeff, site.cosine))
    # Bound the absolute value of the whole derivative, allowing cancellation.
    slopes = [(j*z*l, j*z*r) for j, (z, (l, r)) in enumerate(zip(coeff, site.sine))]
    deriv = max(-sum(map(min, slopes)), sum(map(max, slopes)))
    second = sum(j*j*abs(z) for j, z in enumerate(coeff))
    d = 40*SCALE
    lower = 2*d*d*at - 2*d*deriv - TRIG*second
    return max(0, site.weight*lower//(2*d*d*TRIG))


def totals(board, row):
    """Enclose cosine moments before debits using both original slacks."""
    if board.count != MODES:
        raise ValueError("Expected all 49 frequencies.")
    slack = slacks(board, row, board.bounds(()))
    low, high = archimedean(N, 0)
    return ((low, high),) + tuple(
        (low-slack[-j], slack[j]-low) for j in range(1, MODES+1))


def price(moments, coeff):
    """Upper total. A negative coefficient uses the lower moment endpoint."""
    if len(moments) != len(coeff):
        raise ValueError("Missing moment or coefficient.")
    return sum(max(z*l, z*r) for z, (l, r) in zip(coeff, moments))


def survivors(starts, keep):
    """Yield precisely the rows passing the separate and nine public tests."""
    bins = tuple(starts)
    validate(bins)
    board = Board(MODES)
    sites = tuple(map(atom, bins))
    tests = [cosine_coeff(*h) for h in SHORT + LONG]
    costs = [(a, sum(charge(a, t) for t in sites)) for a in tests]
    for row in vectors(board.groups(board.bounds(bins), keep)):
        moments = totals(board, row)
        if all(price(moments, a) >= cost for a, cost in costs):
            yield row


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--keep", action="append", default=[], metavar="P=A")
    args = parser.parse_args()
    try:
        bins = tuple(map(int, sys.stdin.read().split()))
        hints = [tuple(map(int, k.split("="))) for k in args.keep]
        keep = dict(hints)
        if len(keep) != len(hints):
            raise ValueError("A prime was disclosed twice.")
        count = 0
        for row in survivors(bins, keep):
            print(*row)
            count += 1
        print("Surviving rows", count)
        if not count:
            sys.exit("Inconsistent data or assumptions.")
    except ValueError as error:
        parser.error(str(error))
