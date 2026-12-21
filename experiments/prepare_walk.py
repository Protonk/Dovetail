"""Choose a departure on Stein's curve without seeing the instruction."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import count
from math import floor

from gram_height import Interval
from one_height import full_height, ruler
from which_ten import P


def plus(a, b):
    """Independent chord calculation over Q, on the original equation."""
    if a is None or b is None:
        return b if a is None else a
    x, y = a
    u, v = b
    if x == u and y+v+x == 0:
        return None
    m = F(3*x*x-2*x-79-y, 2*y+x) if x == u else F(y-v, x-u)
    z = m*(m+1)+1-x-u
    w = m*(x-z)-y-z
    assert w*w+z*w == z**3-z*z-79*z+289
    return z, w


def rational(row):
    point = None
    for n, (x,y) in zip(row, P):
        for _ in range(abs(n)):
            point = plus(point, (x, y if n >= 0 else -x-y))
    return point


def height(point, stage):
    if point is None:
        return Interval(F(0), F(0))
    return full_height(point[0], stage)


def linear_term(point, stage):
    """Polarize against the two short steps separately. Taking eight
    doublings of P+D directly makes much larger integer coordinates."""
    h = height(point, stage)

    def pair(other):
        # Twice the height pairing of point with other.
        if point is None:
            return h
        if point == other:
            return h.scale(2)
        return height(plus(point, other), stage) - h - height(other, stage)

    return pair(P[2]).scale(2) - pair(P[1]).scale(6)


def certificate(linear, c):
    """Two strict inequalities imply the same lower bound at every integer."""
    ratio = linear.scale(-1).over(c)
    z = floor(ratio.lo)
    low = linear + c.scale(z)
    high = linear + c.scale(z+1)
    if low.hi < -5 and high.lo > 5:
        return z, low, high


def prepare(point, last=None):
    """Given an actual rational departure, return a choice, never a guess.
    With no cutoff the two strict tests together ensure termination.
    """
    if point is not None:
        x, y = point
        if y*y+x*y != x**3-x*x-79*x+289:
            raise ValueError("point off Stein's curve")
    for stage in (count(5) if last is None else range(5, last+1)):
        _, b, c = ruler(stage)
        linear = linear_term(point, stage)
        for name, slope in (("P", linear), ("P+84S", linear+b.scale(84))):
            ok = certificate(slope, c)
            if ok:
                return (name, stage, *ok)


def report(point, last):
    result = prepare(point, last)
    if not result:
        print(point, "unresolved through", last)
        return
    name, stage, z, low, high = result
    print(point, name, "stage", stage, "sums", z, z+1,
          "factors in millionths", low.units(6), high.units(6))


def trial():
    for point in (None, *P):
        report(point, 8)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("point", nargs="*", help="O or a pair of rational coordinates")
    parser.add_argument("--last", type=int, help="stop even without a certificate")
    args = parser.parse_args()
    if not args.point:
        trial()
    elif args.point == ["O"]:
        report(None, args.last)
    elif len(args.point) == 2:
        report(tuple(map(F, args.point)), args.last)
    else:
        parser.error("expected O or two rational coordinates")
