"""Exact review of quadratic fifth gaps, with one permitted query removed."""
from argparse import ArgumentParser
from fractions import Fraction as F

from anchors import gap, signal_for


def review_slope(y, a, d, c):
    """None is the special review; an ordinary review publishes d."""
    y, a, d, c = map(F, (y, a, d, c))
    if not y:
        raise ValueError("missing query must be nonzero")
    if (d, c) in ((0, 1/y), (1, -1/y)) or (d in (0, 1) and a == c == 0):
        return None
    return d


def slope_signal(a, d, c):
    """Fifth gap a + (d-c/2)t + c*t²/2 with two earlier agreements."""
    a, d, c = map(F, (a, d, c))
    return signal_for(a, d-c/2, c/2)


def signed_change(signal, x):
    x = F(x)
    return gap(signal, x+1)-gap(signal, x)


def read_slope(review, x, change):
    """Decide zero curvature from signed change at a permitted site."""
    if not F(x):
        raise ValueError("a nonzero query is required")
    return change in (0, 1) if review is None else change == review


def special_sheets(y):
    y = F(y)
    if not y:
        raise ValueError("missing query must be nonzero")
    return ((F(0), F(0), F(0)), (F(0), F(1), F(0)),
            (F(0), F(0), 1/y), (F(0), F(1), -1/y))


def ordinary_witnesses(y, d):
    """Zero and nonzero sheets giving an ordinary review at every d."""
    y, d = F(y), F(d)
    return (F(1), d, F(0)), (F(1), d, 2/y)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--missing', type=F, default=F(1, 2))
    parser.add_argument('--at', type=F, nargs='+', default=[F(-1), F(1), F(2)])
    args = parser.parse_args()
    y = args.missing
    print('missing query', y)
    print('coordinates: constant, first change, third gap')
    print('signed changes: first, requested, then explicit excluded query')
    for a, d, c in special_sheets(y):
        signal = slope_signal(a, d, c)
        review = review_slope(y, a, d, c)
        print((str(a), str(d), str(c)), 'special', review is None,
              'impulses', [(str(u), str(w)) for u, w in signal])
        print(' ', signed_change(signal, 0),
              *(signed_change(signal, x) for x in args.at),
              '| excluded:', signed_change(signal, y))
    print('exact rational sums, no truncation or omitted tail')


if __name__ == '__main__':
    main()
