"""Which dates can still fit a closed interval? Exact arithmetic, no curve data.

python3 -B experiments/depth.py 13 19 --below 8 --exclude 2
The columns give index, positive odd multiplier, k, ratio, first losing level.
"""
from argparse import ArgumentParser
from fractions import Fraction
from math import isqrt
from typing import NamedTuple


class Candidate(NamedTuple):
    index: int
    odd: int
    k: int

    def ratio(self):
        return Fraction(self.odd << self.k, self.index)**2

    def first_loss(self):
        return 1 << (self.k + 1)


def candidates(low, high, below, exclude=()):
    """All 4**k * odd**2 / index**2 in [low, high] for 1 <= index < below.

    Each exclusion forbids a divisor of the index. k >= 1 and odd >= 1.
    Supply exact rational bounds. An empty result indicates inconsistent data.
    """
    if not all(isinstance(x, (int, Fraction)) for x in (low, high)):
        raise TypeError("use integers or fractions for both endpoints")
    if low > high or low < 0 or below < 2:
        raise ValueError("need 0 <= low <= high and at least one index")
    exclude = tuple(exclude)
    if any(not isinstance(p, int) or p < 2 for p in exclude):
        raise ValueError("each forbidden divisor must be an integer >= 2")
    for i in range(1, below):
        if any(i % p == 0 for p in exclude):
            continue
        # One possible numerator m = odd * 2**k for each positive even m.
        upper = isqrt((high*i*i)//1)
        for m in range(2, upper+1, 2):
            if m*m < low*i*i:
                continue
            odd, k = m, 0
            while odd % 2 == 0:
                odd //= 2
                k += 1
            yield Candidate(i, odd, k)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("low", type=Fraction)
    parser.add_argument("high", type=Fraction)
    parser.add_argument("--below", type=int, required=True)
    parser.add_argument("--exclude", type=int, nargs="*", default=[])
    args = parser.parse_args()
    rows = list(candidates(args.low, args.high, args.below, args.exclude))
    print("index odd k ratio first_loss")
    for a in rows:
        print(*a, a.ratio(), a.first_loss())
    if not rows:
        print("no compatible entry")


if __name__ == "__main__":
    main()
