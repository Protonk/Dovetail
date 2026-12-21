"""Move on two sheets. A unit of the requested direction is the input vector.

python3 -B experiments/two_squares.py 1 0
python3 -B experiments/two_squares.py 3 4
"""
from argparse import ArgumentParser
from itertools import combinations
from math import gcd

from crossings import walk

STRAIGHT = ((5, 0), (0, 5))
TURNED = ((3, 4), (-4, 3))


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def move(pair, counts):
    i, j = counts
    return tuple(i*a + j*b for a, b in zip(*pair))


def first(pair, direction):
    """Return the least positive multiple and its signed instruction counts."""
    a, b = pair
    d = det(a, b)
    if d == 0:
        raise ValueError("two independent arrows required")
    u, v = det(direction, b), det(a, direction)
    n = abs(d)//gcd(d, u, v)
    return n, (n*u//d, n*v//d)


def trace(pair, word):
    """A and B use the arrows. Lower case reverses them."""
    arrows = dict(zip("ABab", (*pair, *[(-x, -y) for x, y in pair])))
    return walk((0, 0), word, lambda p, w: (p[0]+arrows[w][0], p[1]+arrows[w][1]))


def square(v):
    return v[0]**2 + v[1]**2


def readings(pair, word):
    path = trace(pair, word)
    return [square((x-u, y-v)) for (x,y), (u,v) in combinations(path.states, 2)]


def strip(low, high):
    """Find an east arrival on the turned sheet, or a missing counter residue.

    Rows are inclusive. For height h after j forward steps, h = 4*j mod 7.
    Pick the seven lowest consecutive lines containing zero when possible.
    """
    if not low <= 0 <= high:
        raise ValueError("the strip must contain the start")
    base = max(low, -6)
    heights = [base + (4*j-base) % 7 for j in range(8)]
    for j, y in enumerate(heights):
        if y > high:
            return None, j
    word = "".join("A" if u < v else "b" for u, v in zip(heights, heights[1:]))
    return word, None


def reductions(p, multiplier, pair):
    from interchange import Reduction
    r = Reduction(p)
    return tuple(r.mul(multiplier, r.point(i, j)) for i, j in pair)


def trial():
    from depth import candidates
    from third_road import twist_heights
    print("First multiple, counts. One unit is the given vector.")
    for direction in ((1, 0), (3, 4), (3, -4)):
        print(direction, first(STRAIGHT, direction), first(TURNED, direction))
    for word in ("AAAbbbb", "AaBAab"):
        print(word, readings(STRAIGHT, word))
        print(word, readings(TURNED, word))
    print("p, multiplier, original, straight, turned. None is infinity.")
    for p, m in ((5, 1), (43, 1), (43, 8)):
        print(p, m, *(reductions(p, m, pair) for pair in
                       (((1, 0), (0, 1)), STRAIGHT, TURNED)))
    x, y, z = twist_heights()
    print("First squared lengths in millionths",
          x.scale(25).units(6), (z.scale(12) - x.scale(3) + y.scale(4)).units(6))
    print("Closed [13,19]. Index, odd part of square root, k, ratio, first loss.")
    rows = list(candidates(13, 19, 8))
    for a in rows:
        print(*a, a.ratio(), a.first_loss())
    for size in range(5):
        for excluded in combinations((2, 3, 5, 7), size):
            kept = list(candidates(13, 19, 8, excluded))
            print("exclude", excluded, "levels", sorted({a.first_loss() for a in kept}),
                  "orders", sorted({(a.odd << a.k)**2 for a in kept}))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("direction", type=int, nargs="*")
    parser.add_argument("--trial", action="store_true")
    parser.add_argument("--strip", nargs=2, type=int, metavar=("LOW", "HIGH"))
    args = parser.parse_args()
    if args.trial:
        trial()
    elif args.strip:
        word, missing = strip(*args.strip)
        if word is None:
            print("blocked at counter", missing, "height must equal", 4*missing % 7, "mod 7")
        else:
            print(word, trace(TURNED, word).states)
    elif len(args.direction) == 2 and any(args.direction):
        for pair in (STRAIGHT, TURNED):
            n, counts = first(pair, args.direction)
            print(pair, "multiple", n, "counts", counts, "arrival", move(pair, counts))
    else:
        parser.error("supply a nonzero integer pair or --trial")
