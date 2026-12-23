"""Check the old 98 zero tests and their three-frequency consequences.

Run with python3 -B experiments/zero_joint.py. The proof, observation
contract and replay logs are in reports/zero-editor/joint.md. Analytic
enclosures are imported from zero_reader and zero_weights. No curve input.
"""
from fractions import Fraction
from functools import lru_cache

from zero_editor import intervals
from zero_reader import Board, N, PRIMES, SCALE, validate, vectors
from zero_weights import TRIG, UNIT, archimedean, trig, waves, witness

MODES = 49
# The three indices are signed. Different choices can permute the same terms.
TRIPLES = tuple((s*j, u*k, s*u*(k-j))
                for j in range(1, MODES) for k in range(j+1, MODES+1)
                for s in (-1, 1) for u in (-1, 1))

GIVEN = {13: -6, 17: -6, 19: -8}
# Reference rows for the replay only. The search starts with Board.groups.
TARGET = (-1, -3, -4, -5, -6, -6, -6, -8)
ROW_B = (-1, -3, -3, -4, -6, -6, -6, -8)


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


def prefixes(board, starts):
    """Yield (old prime sum bounds, lower residual mass), including cut zero."""
    starts = tuple(starts)
    validate(starts)
    if board.count != MODES:
        raise ValueError("The joint tests require 49 frequencies.")
    lower = archimedean(N, 0)[0]
    lo, hi = board.bounds(())
    yield (lo, hi), lower
    for k in starts:
        lower -= debit(k)
        plus, minus = witness(k, SCALE, MODES)
        lo = tuple(x+y for x, y in zip(lo, minus))
        hi = tuple(x-y for x, y in zip(hi, plus))
        yield (lo, hi), lower


def slacks(board, row, bounds):
    """Use indices +j and -j for the original upper slacks. Zero is unused."""
    minus, plus = board.marginals(row, bounds)
    return (0,) + plus + minus[::-1]


def certificate(slack, lower):
    """Least upper bound among the listed triples, with the first minimizer."""
    if len(slack) != 2*MODES+1:
        raise ValueError("Expected the slacks at all 49 frequencies.")
    a, b, c = min(TRIPLES, key=lambda t: slack[t[0]] + slack[t[1]] + slack[t[2]])
    return 2*(slack[a]+slack[b]+slack[c])-3*lower, (a, b, c)


def replay():
    assert N == 234446 and SCALE == 10**6 and UNIT == 10**12
    assert PRIMES == (2, 3, 5, 7, 11, 13, 17, 19)
    board = Board(MODES)
    history = tuple(prefixes(board, intervals()))
    print("Prime order", PRIMES, "bins", len(history)-1, "signed choices", len(TRIPLES))
    for keep, old, new, rival in (
        (GIVEN, 38, 33, TARGET[:4]+(-5,)+TARGET[5:]),
        ({}, 168, 112, TARGET[:-1]+(-7,)),
    ):
        print("Disclosures", keep)
        # Old slacks are nonincreasing since every debit is nonnegative.
        before = sorted(vectors(board.groups(history[old-1][0], keep)))
        assert before == sorted([TARGET, ROW_B if keep else rival])
        assert list(vectors(board.groups(history[old][0], keep))) == [TARGET]
        print("Separate tests at", old-1, before)
        print("First singleton on 98 separate tests", old, TARGET)

        # Do not assume monotonicity for the additional rounded inequalities.
        for n, (bounds, lower) in enumerate(history[:new]):
            for row in (TARGET, rival):
                slack = slacks(board, row, bounds)
                assert min(slack[1:]) >= 0
                bound, test = certificate(slack, lower)
                assert bound >= 0
                if n == new-1 and row == rival:
                    print("Survives every prefix through", n, row, "minimum here", bound, test)

        bounds, lower = history[new]
        rows = sorted(vectors(board.groups(bounds, keep)))
        survivors = []
        print("At", new, "old rows", len(rows), "residual lower bound", lower)
        for row in rows:
            bound, test = certificate(slacks(board, row, bounds), lower)
            print(row, "minimum", bound, test)
            if bound >= 0:
                survivors.append(row)
        assert survivors == [TARGET]
        print("First singleton with joint tests", new, survivors[0])

    bounds, lower = history[37]
    slack = slacks(board, ROW_B, bounds)
    assert min(slack[1:]) >= 0
    terms = (slack[-6], slack[32], slack[-26])
    value = 2*sum(terms)-3*lower
    assert value < 0
    print("Row B at 37, slacks (-6,+32,-26)", terms, "L", lower, "bound", value)


if __name__ == "__main__":
    replay()
