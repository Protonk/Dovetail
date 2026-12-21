"""Sharp gaps from three exact samples centred at an integer minimum."""
from argparse import ArgumentParser, ArgumentTypeError
from fractions import Fraction
from typing import NamedTuple


class Gap(NamedTuple):
    distance: Fraction
    pair: tuple[int, int]
    half_shifted: bool = False


def coefficients(left, middle, right):
    """Recover slope and curvature in coordinates centred at the middle."""
    left, middle, right = map(Fraction, (left, middle, right))
    b = (right-left)/2
    c = (left+right)/2-middle
    if c <= 0 or middle > min(left, right):
        raise ValueError("need positive curvature and a middle reading no higher than either neighbour")
    return b, c


def three_readings(left, middle, right):
    """The exact minimum and an attaining pair of signed integer indices."""
    b, c = coefficients(left, middle, right)
    return min(Gap(c-b, (-1, 0)),
               Gap(c+b, (0, 1)),
               Gap(2*abs(b), (-1, 1)),
               key=lambda gap: gap.distance)


def both_grids(left, middle, right):
    """The exact minimum over within-grid pairs on q(t) and q(t+1/2).

    Indices of a half-shifted witness refer to the second grid.
    """
    b, c = coefficients(left, middle, right)
    z = (-b/c)//1
    z = min((z, z+1), key=lambda n: abs(b+c*n))
    shifted = z % 2 == 0
    i = (z-1-int(shifted))//2
    return Gap(abs(b+c*z), (i, i+1), shifted)


def rational_argument(value):
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ArgumentTypeError(f"invalid rational number: {value!r}") from exc


def main():
    parser = ArgumentParser(
        description=__doc__,
        epilog="For negative fractional readings, use -- before the readings: "
               "--threshold 1 -- -7/2 -5 1/2.",
    )
    parser.add_argument("left", type=rational_argument)
    parser.add_argument("middle", type=rational_argument)
    parser.add_argument("right", type=rational_argument)
    parser.add_argument("--threshold", type=rational_argument, default=Fraction(5))
    args = parser.parse_args()
    readings = args.left, args.middle, args.right
    try:
        first = three_readings(*readings)
        paired = both_grids(*readings)
    except ValueError as exc:
        parser.error(str(exc))
    for name, result in (("one grid", first), ("both grids", paired)):
        grid = "half-shifted grid" if result.half_shifted else "first grid"
        i, j = result.pair
        passed = result.distance > args.threshold
        print(f"{name}: minimum {result.distance} at {i}, {j} on the {grid}; "
              f"strictly greater than {args.threshold}: {passed}")


if __name__ == "__main__":
    main()
