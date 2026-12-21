"""Exact paired clock checks on the original model. No height oracle."""
import argparse
from functools import lru_cache
from itertools import product
from which_ten import add, points, times, value

R = (0, -3, 1, 0)
S = (-5, 0, -10, 0)
P1 = (1, 0, 0, 0)


def scale(n, vector):
    return tuple(n*x for x in vector)


def cycle(p, generator, order):
    readings = [None]
    for _ in range(order):
        readings.append(add(p, readings[-1], generator))
    assert readings[-1] is None
    assert len(set(readings[:-1])) == order
    assert all(times(p, k, generator) == entry
               for k, entry in enumerate(readings[:-1]))
    return readings[:-1]


def label(a, b):
    return (b-2*a) % 8


@lru_cache(maxsize=1)
def coordinate_tables():
    at13 = cycle(13, value(13, R), 20)
    at53 = cycle(53, (5, 50), 16)
    other53 = cycle(53, (0, 17), 4)
    assert at53[2] == value(53, R)
    coords13 = {pt: a for a, pt in enumerate(at13)}
    coords53 = {add(53, pt, other): (b, c)
                for b, pt in enumerate(at53)
                for c, other in enumerate(other53)}
    assert set(coords13) == points(13) and len(coords13) == 20
    assert set(coords53) == points(53) and len(coords53) == 64
    return coords13, coords53


def coordinates(vector):
    """Read the two reductions of a sum of the four rational points."""
    coords13, coords53 = coordinate_tables()
    a = coords13[value(13, vector)]
    b, c = coords53[value(53, vector)]
    return a, b, c


def choice(a, b, c):
    """The chosen movement relies only on the additive label."""
    move = label(a, b) == 0
    return move, (a % 20, (b + 4*move) % 16, c % 4)


def run():
    coords13, coords53 = coordinate_tables()
    for (a, i), (b, j) in product(coords13.items(), repeat=2):
        assert coords13[add(13, a, b)] == (i+j) % 20
    for (a, (i, j)), (b, (k, l)) in product(coords53.items(), repeat=2):
        assert coords53[add(53, a, b)] == ((i+k) % 16, (j+l) % 4)

    diagonal = {coordinates(scale(k, R)) for k in range(40)}
    assert diagonal == {(k % 20, 2*k % 16, 0) for k in range(40)}
    assert len(diagonal) == 40
    shift = scale(84, S)
    assert coordinates(shift) == (0, 4, 0)
    for p in (5, 11, 13, 17, 19):
        assert value(p, shift) is None
    for a, b, c in product(range(20), range(16), range(4)):
        _, out = choice(a, b, c)
        assert label(*out[:2]) != 0 and out not in diagonal
        assert label((a+1) % 20, (b+2) % 16) == label(a, b)

    ps = [coordinates(tuple(int(i == j) for i in range(4))) for j in range(4)]
    assert ps == [(14, 1, 2), (16, 13, 2), (9, 9, 2), (18, 10, 1)]
    for p in (13, 53):
        r = value(p, R)
        x = value(p, P1)
        u = value(p, shift)
        assert times(p, 8, x) == times(p, 12, r)
        assert u == add(p, times(p, 4, x), times(p, 24, r))

    assert label(*coordinates((-3, 0, 0, 0))[:2]) == 1
    assert label(*coordinates((-3, -3, 1, 0))[:2]) == 1
    outside = coordinates((2, 0, 0, 1))
    assert label(*outside[:2]) == 0 and outside[2] == 1
    assert outside not in diagonal
    assert coordinates((1, 1, 0, 5)) == (0, 0, 1)
    witnesses = {coordinates((i+k, k, j, 5*k))
                 for i, j, k in product(range(80), range(4), range(4))}
    assert len(witnesses) == 1280
    origin = coordinates(scale(0, P1))
    rival = coordinates(scale(-1, shift))
    assert origin == (0, 0, 0) and rival == (0, 12, 0)
    assert label(*rival[:2]) == 4 and label(*origin[:2]) == 0
    assert label(*rival[:2]) % 2 == label(*origin[:2]) % 2
    assert (rival[0], (rival[1]+4) % 16, rival[2]) == origin
    assert all(label(*coordinates(scale(k, P1))[:2]) != 0 for k in (-1, 1, 2))

    print("13: 20 points, all on the R clock")
    print("53: 64 points, coordinates modulo 16 and 4; R=(2,0)")
    print("R table: 40 rows; all 1280 pairs tested")
    print("All 1280 pairs have rational witnesses; generator coordinates", ps)
    print("Rational witnesses: 8P1=12R and J=4P1+24R locally")
    labels = [label(*coordinates(scale(k, P1))[:2]) for k in range(8)]
    assert sorted(labels) == list(range(8))
    print("Rational labels of kP1:", labels)
    print("Parity collision at O and -J; zero flag loses addition")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--coords", type=int, nargs=3, metavar=("A", "B", "C"),
                      help="author supplies paired cyclic coordinates modulo 20, 16, 4")
    mode.add_argument("--point", type=int, nargs=4, metavar=("I", "J", "K", "L"),
                      help="author supplies coefficients of P1 through P4")
    args = parser.parse_args()
    if args.coords is None and args.point is None:
        run()
        return
    a, b, c = args.coords if args.coords is not None else coordinates(args.point)
    move, after = choice(a, b, c)
    print("Reader's mark:", label(a, b))
    print("Instruction:", "move by 84S" if move else "stay")
    print("Final mark:", label(*after[:2]))


if __name__ == "__main__":
    main()
