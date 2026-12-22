"""Two permanent offsets on the retuned walk; exact finite replay."""
from argparse import ArgumentParser
from itertools import product
from collections import defaultdict

MOVES = (-2, -1, 0, 1)


def history(n, a, b, moves, *, curve=False):
    """Return integer departures and published residue pairs."""
    states, pairs = [n], []
    for k in moves:
        if k not in MOVES:
            raise ValueError("illegal move")
        if curve:
            from tuning import compare, find_turn
            m = find_turn(lambda j: compare(n, int(k < 0), k % 2, 8, j, j+1))
            if m != 8*n-1063*k:
                raise ArithmeticError("unexpected calibrated turn")
        else:
            m = 8*n-1063*k
        pairs.append(((n+a) % 7, (m+b) % 7))
        states.append(m)
        n = m
    return states, pairs


def decode(delta):
    matches = [k for k in MOVES if k % 7 == delta % 7]
    if not matches:
        raise ValueError("incompatible readings")
    return matches[0]


def witnesses(round_number, *, keep_close=False):
    if round_number < (4 if keep_close else 3):
        raise ValueError("no gap of that length")
    a = (-1, 0) + (0,)*(round_number-3) + (-1,)
    b = (0,) + (0,)*(round_number-3) + (-1, 0)
    return ((0, 0, 1, a), (0, 0, 0, b))


def replay():
    first, second, later = defaultdict(set), defaultdict(set), defaultdict(set)
    for n, a, b in product(range(7), repeat=3):
        for moves in product(MOVES, repeat=3):
            _, (p, q, r) = history(n, a, b, moves)
            y = p[1]
            first[y, p].add(moves[0])
            second[y, q].add(moves[1])
            later[y, r].add(moves[2])
            assert decode(q[1]-y) == moves[1]
            assert decode(r[1]-q[1]) == moves[2]
            d = (y-q[0]) % 7
            assert d == (b-a) % 7
            assert decode(r[1]-r[0]-d) == moves[2]
    assert all(v == set(MOVES) for v in first.values())
    assert all(len(v) == 1 for v in second.values())
    assert any(len(v) > 1 for v in later.values())
    print(f"{7**3 * 4**3} histories; {len(first)} review/first cells, "
          f"{len(second)} review/second cells, {len(later)} review/third cells")
    for gap, keep in ((3, False), (4, True)):
        print(f"Round {gap}; keep second close: {keep}")
        for args in witnesses(gap, keep_close=keep):
            print(args, *history(*args))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--curve", action="store_true", help="also find turns with calibrated comparisons")
    args = parser.parse_args()
    replay()
    if args.curve:
        for witness in witnesses(3):
            print("calibrated", witness, *history(*witness, curve=True))
