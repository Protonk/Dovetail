"""Counterfeit fifth gaps with two earlier agreements; exact rational controls."""
from argparse import ArgumentParser, ArgumentTypeError
from fractions import Fraction as F

from other_end import TWELVE, TWICE, pair


def signal_for(a, b, c):
    """Construct an impulse signal whose fifth gap is a+b*t+c*t**2."""
    a, b, c = map(F, (a, b, c))
    # The three basis gaps are 1+6t², 1+6(t-1)² and 1.
    beta = -b/12
    alpha = c/6-beta
    gamma = a-alpha-7*beta
    masses = {}
    for basis, displacement, scale in (
        (TWELVE, 0, alpha),
        (TWELVE, 1, beta),
        (TWICE, 0, gamma),
    ):
        for u, w in basis:
            position = u+displacement
            masses[position] = masses.get(position, F(0))+scale*w
    return tuple((u, w) for u, w in sorted(masses.items()) if w)


def gap(signal, t, page=5):
    left, right = pair(signal, page, t)
    return left-right


def anchor_rival(a, b, c, r, s, new_c):
    """Change curvature preserving two distinct authenticated sites."""
    a, b, c, r, s, new_c = map(F, (a, b, c, r, s, new_c))
    if r == s:
        raise ValueError("need distinct anchor sites")
    delta = new_c-c
    return a+delta*r*s, b-delta*(r+s), new_c


def even_rival(a, c, r, new_c):
    """Change an even quadratic's curvature preserving one radius."""
    a, c, r, new_c = map(F, (a, c, r, new_c))
    return a+(c-new_c)*r*r, F(0), new_c


def syndrome(readings):
    """Two consecutive third differences at sites 0,1,2,3,4."""
    readings = tuple(map(F, readings))
    if len(readings) != 5:
        raise ValueError("need five exact readings")
    a, b, c, d, e = readings
    return d-3*c+3*b-a, e-3*d+3*c-b


def single_error(readings):
    """Possible nonzero single error (position, reported minus true).

    None means either zero syndrome or no one-error explanation.
    No promise about actual correctness is inferred.
    """
    s0, s1 = syndrome(readings)
    if (s0, s1) == (0, 0):
        return None
    columns = ((-1, 0), (3, -1), (-3, 3), (1, -3), (0, 1))
    for i, (u, v) in enumerate(columns):
        magnitude = s0/u if u else s1/v
        if (u*magnitude, v*magnitude) == (s0, s1):
            return i, magnitude
    return None


def rational(value):
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ArgumentTypeError(f"invalid rational number: {value!r}") from exc


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=rational, nargs=5,
                        metavar="Y", help="five exact fifth-gap reports at sites 0 through 4")
    args = parser.parse_args()
    if args.samples is not None:
        print("third differences", *syndrome(args.samples))
        repair = single_error(args.samples)
        if repair is not None:
            i, error = repair
            readings = list(args.samples)
            readings[i] -= error
            print("if exactly one report was wrong:", i, "error", error)
            print("corrected reports under that promise:", *readings)
            print("third gap under that promise:", readings[2]-2*readings[1]+readings[0])
        elif syndrome(args.samples) == (0, 0):
            print("compatible quadratic; no evidence of inconsistency")
        else:
            print("at least two wrong reports if the earlier agreements hold")
        return
    actual = signal_for(1, 0, 6)
    rival = signal_for(*anchor_rival(1, 0, 6, 0, 1, 0))
    even = signal_for(*even_rival(1, 6, 0, 0))
    print("sites: 0 and 1 are authenticated; rival claims zero third gap")
    print("site  actual  rival  even rival")
    for t in (F(-1), F(0), F(1, 2), F(1), F(2)):
        print(t, gap(actual, t), gap(rival, t), gap(even, t))
    print("signed outside change at -1,2:", gap(actual, 2)-gap(actual, -1),
          gap(rival, 2)-gap(rival, -1))
    print("common-offset example at radius 1 (true, shifted, reversed then shifted):")
    true = signal_for(1, 6, 6)
    shifted = signal_for(2, 6, 7)
    reversed_shifted = signal_for(2, -6, 7)
    for t in (-1, 1):
        print(t, *(gap(signal, t) for signal in (true, shifted, reversed_shifted)))


if __name__ == "__main__":
    main()
