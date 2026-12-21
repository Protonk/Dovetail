"""Read two signed differences from the fifth pair of sheets exactly."""
from argparse import ArgumentParser, ArgumentTypeError
from fractions import Fraction as F
from other_end import PULSE, TWELVE, TWICE, pair


def shift(signal, displacement, scale=1):
    return tuple((u+displacement, scale*w) for u, w in signal)


def gap(signal, page, x):
    left, right = pair(signal, page, x)
    return left-right


def signed(signal, x, h):
    if h <= 0:
        raise ValueError("positive stride required")
    a, b, e = (gap(signal, 5, t) for t in (x-h, x, x+h))
    return e-a, a-2*b+e


def required_sum(first, bend, origin=0, stride=1):
    """Exact required sum on indices t = origin + stride*j."""
    first, bend, origin, stride = map(F, (first, bend, origin, stride))
    if stride <= 0:
        raise ValueError("positive grid stride required")
    if not bend:
        return "none" if first else "all"
    return (-first/bend - 2*origin)/stride


def repeat(first, bend, origin=0, stride=1):
    """Return 'all', 'none', or the unique sum in retained-grid indices."""
    s = required_sum(first, bend, origin, stride)
    if isinstance(s, F):
        return int(s) if s.denominator == 1 else "none"
    return s


def exact_number(text):
    try:
        return F(text)
    except (ValueError, ZeroDivisionError):
        raise ArgumentTypeError("expected a finite rational number") from None


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("readings", nargs="*", type=exact_number, metavar="F B",
                        help="two exact signed differences (omit for replay)")
    parser.add_argument("--origin", type=exact_number,
                        help="new centre in original grid units (default 0)")
    parser.add_argument("--stride", type=exact_number,
                        help="positive new stride in original grid units (default 1)")
    args = parser.parse_args()
    if not args.readings and args.origin is None and args.stride is None:
        replay()
        return
    if len(args.readings) != 2:
        parser.error("supply exactly two signed differences F and B")
    origin = 0 if args.origin is None else args.origin
    stride = 1 if args.stride is None else args.stride
    if stride <= 0:
        parser.error("positive grid stride required")

    s = required_sum(*args.readings, origin, stride)
    if s == "all":
        print("Every pair of distinct integer indices ties.")
    elif s == "none":
        print("No distinct integer indices tie (linear gap).")
    elif s.denominator != 1:
        print(f"Required sum {s}. No distinct integer indices tie.")
    else:
        i, j = (0, int(s)) if s else (-1, 1)
        print(f"Required sum {s}. For example, indices {i} and {j} tie.")
        print(f"Their sites in original grid units are "
              f"{origin+stride*i} and {origin+stride*j}.")


def replay():
    cases = (
        ("half", shift(TWELVE, F(1, 2))),
        ("third", shift(TWELVE, F(1, 3))),
        ("scaled third", shift(TWELVE, F(1, 3), F(3, 2))),
        ("constant", TWICE),
        ("linear", PULSE + shift(PULSE, 1, -1)),
    )
    for name, signal in cases:
        first, bend = signed(signal, 0, 1)
        print(name, "F B", first, bend, "sum", repeat(first, bend),
              "even grid", repeat(first, bend, 0, 2),
              "2 mod 3 grid", repeat(first, bend, 2, 3))
    single = ((0, 1),)
    print("single impulse", signed(single, 1, 1),
          "actual tie", gap(single, 5, -1) == gap(single, 5, 1))


if __name__ == "__main__":
    main()
