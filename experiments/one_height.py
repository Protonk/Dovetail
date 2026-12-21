"""A single height on Stein's walk. Full x-height, rational enclosures."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import floor, isqrt
from typing import NamedTuple

import gram_height as gh
from three_visits import S, D, add, scale


def coefficients(v):
    """Expand H(v) in H(P_i) and H(P_i+P_j), i,j <= 3."""
    x, y, z, last = v
    if last != 0:
        raise ValueError("only the first three points are in this basis")
    return (x*(x-y-z), y*(y-x-z), z*(z-x-y), x*y, x*z, y*z)


@lru_cache(None)
def inputs(stage):
    points = gh.P[:3]
    xs = [x for x, _ in points] + [gh.chord_x(p, q) for p, q in combinations(points, 2)]
    return tuple(gh.height(x, stage).scale(2) for x in xs)


def ruler(stage, start=S, step=D):
    def dot(row):
        return sum((h.scale(n) for h, n in zip(inputs(stage), row)),
                   gh.Interval(F(0), F(0)))

    a, c, together = map(coefficients, (start, step, add(start, step)))
    b = tuple(u-x-y for u, x, y in zip(together, a, c))
    return dot(a), dot(b), dot(c)


def reading(k, stage=5, start=S):
    row = coefficients(add(start, scale(k, D)))
    return sum((h.scale(n) for h, n in zip(inputs(stage), row)),
               gh.Interval(F(0), F(0)))


def separation(b, c):
    """A lower bound for all differences with distinct integer indices."""
    if c.lo <= 0:
        return None, F(0)
    ratio = b.scale(-1).over(c)
    n = floor(ratio.lo)
    return ratio, max(F(0), min(ratio.lo-n, n+1-ratio.hi))*c.lo


class Candidate(NamedTuple):
    step: int
    height: gh.Interval
    contained: bool


def decode(lo, hi, last=6):
    """Inclusive rational window, in full height units. A partial overlap
    is a candidate only. The width limit comes from the fixed departure S.
    """
    if hi < lo or hi-lo > 64 or last < 5:
        raise ValueError("use a window of width 0 to 64 and at least five doublings")
    a, b, c = ruler(5)
    assert a.lo > 279 and -203 < b.lo <= b.hi < -197 and 125 < c.lo <= c.hi < 128
    # For |k| >= 2, 125*k^2 - 203*|k| + 279 > 20*k^2.
    bound = max(1, isqrt(max(0, floor(hi / F(20)))))
    possible = {k: None for k in range(-bound, bound+1)}
    for stage in range(5, last+1):
        kept = []
        for k, previous in possible.items():
            v = reading(k, stage)
            if previous is not None:
                v = gh.Interval(max(v.lo, previous.lo), min(v.hi, previous.hi))
            if lo <= v.hi and v.lo <= hi:
                candidate = Candidate(k, v, lo <= v.lo and v.hi <= hi)
                if candidate.contained:
                    return [candidate]  # the separation theorem excludes every other k
                kept.append(candidate)
        if not kept:
            break
        possible = {r.step: r.height for r in kept}
    return kept


def trial():
    print("full x-height, endpoints in millionths, gap rounded down")
    print("S, D, S+D in six heights", *(coefficients(v) for v in (S, D, add(S, D))))
    for j in range(2, 7):
        a, b, c = ruler(j)
        ratio, gap = separation(b, c)
        print("stage", j, "a,b,c", *(v.units(6) for v in (a,b,c)),
              "-b/c", ratio.units(6) if ratio else "unresolved",
              "gap >=", floor(gap*10**6))
    print("stage 5 inputs", *(v.units(6) for v in inputs(5)))
    for k in (-35, 35):
        print("k", k, "H(S+kD)", reading(k).units(6))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--between", type=F, nargs=2, metavar=("LOW", "HIGH"))
    parser.add_argument("--last", type=int, default=6, help="last doubling stage")
    args = parser.parse_args()
    if args.between is None:
        trial()
    else:
        found = decode(*args.between, last=args.last)
        if not found:
            print("no possible instruction")
        for k, height, inside in found:
            print("certified" if inside else "unresolved", k,
                  "height in millionths", *height.units(6))
