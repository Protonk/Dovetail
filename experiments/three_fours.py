"""Rue's instrument. The producer reads the archived coefficients once.
The reader takes only (site, valuation lower bound) pairs. See reports/sol-23.
"""
import argparse
from math import inf
from pathlib import Path

RECORD = Path(__file__).resolve().parents[1] / "reports" / "sol-23"


def v(n):
    if n == 0:
        return inf
    k = 0
    while n % 5 == 0:
        k += 1
        n //= 5
    return k


def depth(t):
    if not t or t % 5:
        raise ValueError("use a nonzero multiple of 5")
    return v(t)


def file_b(t):
    """Return (bound, exact). Only c2,c3,c4 mod 3125, c0=c1=0 are used."""
    k = depth(t)
    precision = min(5 + 2*k, 5*k)  # unknown digits and the entire tail
    value = (625 + 1250*t + 2401*t*t)*t*t
    return min(v(value), precision), v(value) < precision


def two_or_cubic(slips):
    """Return a forcing pair of sites or one site j for T^3(T-j).
    Forcing presupposes attainable data. A single slip never forces two.
    """
    if not slips:
        raise ValueError("give at least one slip")
    scored = [(bound - 3*depth(t), t) for t, bound in slips]
    _, j = max(scored)
    for r, t in scored:
        if r > v(t-j):
            return j, t
    return (j,)


def describe(slips):
    sites = two_or_cubic(slips)
    if len(sites) == 1:
        return f"order three fits via T^3 (T - ({sites[0]}))"
    u, w = sites
    return f"{u} and {w} force v(c2) = {v(u)+v(w)} on attainable data"


def run():
    print("T   A   B   (v(5) = 1)")
    for t in (5, 25, 125, 625, 50, -50, 175):
        b, exact = file_b(t)
        print(f"{t:>4} {4*depth(t):>2}  {'' if exact else '>= '}{b}")
    for sites in ((5, 25, 125), (50,), (50, 175), (50, -50)):
        slips = [(t, file_b(t)[0]) for t in sites]
        print("Lower bounds", slips, describe(slips))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slip", type=int, nargs=2, metavar=("SITE", "LOWER"), action="append")
    args = parser.parse_args()
    if args.slip:
        try:
            print(describe(args.slip))
        except ValueError as error:
            parser.error(str(error))
    else:
        run()
