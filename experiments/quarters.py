"""The last coordinate on Stein's curve. Replay the six-height calculation."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

from crossings import UNKNOWN
import shared_heights as heights


TIE = "tie"
PROBES = tuple(F(i, 100) for i in (3149, 3150, 3151, 3163))


def to_odd(x):
    """Keep an integer. Otherwise choose the odd one of its two neighbors."""
    k, r = divmod(x, 1)
    return k if r == 0 or k % 2 else k+1


def quarter(x):
    return F(to_odd(4*x), 4)


def nearest(x, parts=1):
    """Return a multiple of 1/parts, keeping exact ties visible."""
    k, r = divmod(parts*x, 1)
    if 2*r == 1:
        return TIE
    return F(k if 2*r < 1 else k+1, parts)


def squared_bounds():
    """Two enclosures of s^2 from the same archived Gram line."""
    gram = heights.gram_line()
    low, high = heights.intervals(gram).normal2().units(6)
    first = F(low, 10**6), F(high, 10**6)
    # -7u - 4v + 16Q_1 = 9u + 12v + 32w. Divide by 32 in the height space.
    corners = product(*heights.height_box(gram))
    trial = max(heights.height(t, (9, 12, 32)) for t in corners)
    return first, (first[0], min(first[1], F(trial, heights.UNIT * 32**2)))


def last(bounds, scale):
    """Nearest integer to scale/(2s) on a positive interval for s^2."""
    lo, hi = bounds
    if not 0 < lo <= hi or scale <= 0:
        raise ValueError("positive interval and scale required")

    def at(s2):
        square = F(scale**2, 4*s2)
        k = isqrt(square.numerator // square.denominator)
        # Compare with k+1/2 without taking a square root.
        d = 4*square - (2*k+1)**2
        if d == 0:
            return TIE
        return k if d < 0 else k+1

    a, b = at(hi), at(lo)
    if lo == hi or (a == b and a != TIE):
        return a
    return UNKNOWN


def fits(x, bounds):
    return x > 0 and bounds[0] <= F(32, x)**2 <= bounds[1]


def report():
    first, trial = squared_bounds()
    for name, bounds in (("Interval", first), ("With the trial point", trial)):
        print(name, "s^2 in", *map(str, bounds))
        print("scale | last coordinate to nearest")
        for scale in (32, 64, 128, 256):
            answer = last(bounds, scale)
            print(scale, "?" if answer is UNKNOWN else answer, sep=" | ")
    print("x | first | trial | integer | half | quarter | odd quarter")
    for x in PROBES:
        print(x, fits(x, first), fits(x, trial), nearest(x), nearest(x, 2),
              nearest(x, 4), quarter(x), sep=" | ")


def follow_up():
    first, trial = squared_bounds()
    three, six = last(first, 3), last(first, 6)
    print("Scale 3 directly:", three, "| scale 6:", six,
          "| halve and round to even:", round(F(six, 2)))

    # Test the two ends of the open interval 63/2 < x < 253/8.
    corners = list(product(*heights.height_box(heights.gram_line())))
    def below(cut):
        bound = (32/cut)**2
        passed = sum(heights.above(t, bound) for t in corners)
        print("x <", cut, "| positive definite:", passed, "of", len(corners))
        return passed == len(corners)

    lo, hi = F(63, 2), F(253, 8)
    below(lo)  # negative control
    if below(hi) and trial[1] < (32/lo)**2:
        print(4*lo, "< 4x <", 4*hi, "| nearest at scale 256:", 4*lo)


if __name__ == "__main__":
    report()
    follow_up()
