"""One fixed instruction kD. What can a record tell us about k?"""
from argparse import ArgumentParser
from fractions import Fraction
from math import gcd, lcm
from typing import NamedTuple

from stein_walks import D, add, reduce_at, scale
from which_ten import SITES, START, add as local_add, prime

S = START[0]
PLACES = SITES + (19,)


def second(a, b, c):
    return a - 2*b + c


def measure(read, k, spacing=10):
    """read(t) measures S + tD. Allow other rulers too."""
    return second(read(0), read(spacing*k), read(2*spacing*k))


def multiplier(k):
    """Read visits 0,10,20 in units of H(D), the quadratic coefficient."""
    return measure(lambda t: t*t, k)


def record(k, n, places=PLACES):
    """Keep each prime and its full reply. Visit zero is S."""
    if n < 0:
        raise ValueError("visit numbers begin at zero")
    state = add(S, scale(n*k, D))
    return tuple((p, reduce_at(p, state)) for p in places)


def period(p):
    """First positive return of D at a good prime. At most 2p+1 points."""
    if not prime(p) or 234446 % p == 0:
        raise ValueError("expected a good prime")
    step = reduce_at(p, D)
    x = None
    for n in range(1, 2*p+2):
        x = local_add(p, x, step)
        if x is None:
            return n
    raise ArithmeticError("the addition table failed the point bound")


def effective(m, stride):
    if m < 1 or stride < 1:
        raise ValueError("positive period and sampling stride required")
    return m // gcd(m, stride)


class Reading(NamedTuple):
    steps: tuple
    multipliers: tuple


def decode(report, low, high, stride=1):
    """Given visit stride and an offer, return every witness, even at a tie."""
    if low > high or stride < 1:
        raise ValueError("expected nonempty offer and positive stride")
    places = tuple(p for p, _ in report)
    steps = tuple(i for i in range(low, high+1) if record(i, stride, places) == report)
    return Reading(steps, tuple(sorted({multiplier(i) for i in steps})))


def trial():
    print("S =", S, "D =", D)
    for p in PLACES:
        print(p, "S", reduce_at(p, S), "D", reduce_at(p, D), "order", period(p))
    for places in (SITES, PLACES):
        m = lcm(*(period(p) for p in places))
        print("places", places, "period", m)
        print("visit zero", record(1, 0, places))
        for k in (1, 11, 71):
            stream = tuple(record(k, n, places) for n in range(m+1))
            assert stream[0] == stream[-1]
            same = all(r == record(1, n, places) for n, r in enumerate(stream))
            print(k, "first", stream[1], "matches 1 through", m, same,
                  "in units of H(D)", multiplier(k))
        for b in (m//2-1, m//2, m//2+1):
            print("radius", b, "first", record(b, 1, places),
                  decode(record(b, 1, places), -b, b))
    q = lambda t: 7 + 3*t + Fraction(5, 4)*t*t
    for k in (1, 11, -35, 35):
        print(k, "three readings", *(q(n*k) for n in (0, 10, 20)),
              "second", measure(q, k))
    for lo, hi, k, h in [(-34, 36, 36, 1), (-35, 35, 7, 10), (-3, 3, -3, 10)]:
        print("offer", lo, hi, "visit", h, "step", k,
              decode(record(k, h), lo, hi, h))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("step", nargs="?", type=int, default=35)
    parser.add_argument("--offer", nargs=2, type=int, default=(-35, 35))
    parser.add_argument("--stride", type=int, default=1, help="observe every h-th visit")
    parser.add_argument("--places", nargs="+", type=int, default=PLACES)
    parser.add_argument("--trial", action="store_true")
    args = parser.parse_args()
    if args.trial:
        trial()
    else:
        lo, hi = args.offer
        if not lo <= args.step <= hi or args.stride < 1:
            parser.error("step must lie in the offer and stride must be positive")
        places = tuple(args.places)
        m = lcm(*(period(p) for p in places))
        print("period", m, "effective period", effective(m, args.stride))
        report = record(args.step, args.stride, places)
        print("visit", args.stride, report)
        answer = decode(report, lo, hi, args.stride)
        print("possible steps", *answer.steps)
        print("possible readings at 0,10,20 in units of H(D)", *answer.multipliers)
