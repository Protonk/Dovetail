"""Sharp prefix dates for squared polynomials through degree 49.

Run with python3 -B experiments/zero_squares.py. See reports/zero-editor/joint.md.
The nine integer vectors came from a numerical search. Only their entries,
integer arithmetic and rational enclosures enter these checks.
"""
from fractions import Fraction
from functools import lru_cache
from typing import NamedTuple

from zero_editor import intervals
from zero_joint import GIVEN, MODES, TARGET, debit, slacks
from zero_reader import Board, N, SCALE, validate, vectors
from zero_weights import TRIG, archimedean, box, product, trig, waves

# Each pair gives the reflection sign and first 25 entries of a vector.
H14 = (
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

H44 = (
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


def lower_matrix(moments, sites):
    """Integer lower bound on twice the residual Toeplitz quadratic form."""
    for site in sites:
        moments = tuple((l-b, r-a) for (l, r), (a, b) in zip(moments, site.moments))
    assert len(moments) == MODES+1 and all(l <= r for l, r in moments)
    matrix = []
    for i in range(len(moments)):
        row = [sum(moments[abs(i-j)]) for j in range(len(moments))]
        # Subtract twice the sum of the interval radii in this row.
        row[i] -= sum(moments[abs(i-j)][1]-moments[abs(i-j)][0]
                      for j in range(len(moments)))
        matrix.append(row)
    return matrix


def positive_pivots(matrix):
    """Count successive positive leading minors by fraction-free elimination."""
    last = 1
    size = len(matrix)
    while matrix:
        pivot = matrix[0][0]
        if pivot <= 0:
            break
        nxt = []
        for row in matrix[1:]:
            part = []
            for x, y in zip(row[1:], matrix[0][1:]):
                q, rem = divmod(pivot*x-row[0]*y, last)
                assert rem == 0
                part.append(q)
            nxt.append(part)
        matrix, last = nxt, pivot
    return size-len(matrix)


def replay():
    board = Board(MODES)
    bins = intervals()
    validate(bins)
    sites = tuple(map(atom, bins[:44]))
    for n, keep, witnesses, rival in (
        (14, GIVEN, H14, (1, -3, -4, -4, -5, -6, -6, -8)),
        (44, {}, H44, TARGET[:-1]+(-7,)),
    ):
        tests = [cosine_coeff(*h) for h in witnesses]
        charges = [[charge(a, t) for t in sites[:n]] for a in tests]
        costs = [sum(xs) for xs in charges]
        old = board.bounds(bins[:n])
        rows = list(vectors(board.groups(old, keep)))
        print("Cut", n, "disclosures", keep, "separate tests leave", len(rows))
        assert rival in rows
        candidates = [(v, totals(board, v)) for v in rows]
        sizes = []
        for coeff, cost in zip(tests, costs):
            candidates = [(v, m) for v, m in candidates if price(m, coeff) >= cost]
            sizes.append(len(candidates))
        print("After each square", sizes)
        assert [v for v, _ in candidates] == [TARGET]
        print("Survivor", candidates[0][0])

        # The preceding rival and the survivor at the stated cut survive
        # even the full family of squares using the midpoint placements.
        for row, cut in ((rival, n-1), (TARGET, n)):
            moments = totals(board, row)
            assert min(slacks(board, row, board.bounds(bins[:cut]))[1:]) >= 0
            assert all(price(moments, a) >= sum(xs[:cut]) for a, xs in zip(tests, charges))
            pivots = positive_pivots(lower_matrix(moments, sites[:cut]))
            assert pivots == MODES+1
            print("At", cut, row, "positive pivots", pivots)

        other = totals(board, rival)
        balances = [price(other, a)-cost for a, cost in zip(tests, costs)]
        assert min(balances) < 0
        print("Rival at", n, "upper totals less lower debits", balances)


if __name__ == "__main__":
    replay()
