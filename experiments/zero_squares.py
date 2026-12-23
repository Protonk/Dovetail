"""Sharp prefix dates for squared polynomials through degree 49.

Run with python3 -B experiments/zero_squares.py. See reports/zero-editor/joint.md.
The nine integer vectors came from a numerical search. Only their entries,
integer arithmetic and rational enclosures enter these checks.
"""
from zero_editor import intervals
from zero_joint import GIVEN, TARGET
from zero_reader import Board, validate, vectors
from zero_square_reader import (MODES, SHORT as H14, LONG as H44, atom, charge,
                                cosine_coeff, price, slacks, totals)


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
