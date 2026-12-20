"""Use every occurrence of a height together. See teaching/rounding.md.

The main replay reads just the published Gram line. Use --compare to
discard dependencies and to try two different costs on the same points.
"""
from argparse import ArgumentParser
from ast import literal_eval
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import re


ARCHIVE = Path(__file__).resolve().parents[1] / "reports/third-direction"
UNIT = 10**12
BASIS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
BUDGET = F(3, 80)


def gram_line():
    lines = (ARCHIVE / "first.txt").read_text().splitlines()
    line, = (s for s in lines if s.startswith("Gram a,b,c,d,e,f in 10^-12 "))
    return tuple(literal_eval(s) for s in re.findall(r"\([^()]+\)", line))


def height_box(gram):
    """Invert gram_height.enclose's endpoint recipe, including outward rounding."""
    a, b, c, d, e, f = gram

    def summed(x, y, pair):
        # The lower endpoint used BOTH upper heights. A generic enclosure
        # of a pairing would not entitle us to recover this sum interval.
        return 2*pair[0] + x[1] + y[1], 2*pair[1] + x[0] + y[0]

    return a, d, f, summed(a, d, b), summed(a, f, c), summed(d, f, e)


def height(t, row):
    u, v, w, uv, uw, vw = t
    i, j, k = row
    return (u*i*(i-j-k) + v*j*(j-i-k) + w*k*(k-i-j)
            + uv*i*j + uw*i*k + vw*j*k)


def twice_pair(t, x, y):
    return height(t, tuple(i+j for i, j in zip(x, y))) - height(t, x) - height(t, y)


def matrix(t, rows):
    """Twice the Gram matrix in units of 10^-12."""
    return tuple(tuple(twice_pair(t, x, y) for y in rows) for x in rows)


def positive(m):
    """Sylvester's criterion for a real symmetric 3 by 3 matrix."""
    (a, b, c), (b1, d, e), (c1, e1, f) = m
    if (b, c, e) != (b1, c1, e1):
        raise ValueError("symmetric entries required")
    return a > 0 and a*d > b*b and a*d*f+2*b*c*e > a*e*e+b*b*f+c*c*d


def within(g, denominator, bound=BUDGET):
    """Both strict bounds on g/denominator - I, clearing denominators."""
    if denominator <= 0:
        raise ValueError("positive denominator required")
    p, q = bound.numerator, bound.denominator
    return all(positive([
        [s*q*a + (p-s*q)*denominator*(i == j) for j, a in enumerate(row)]
        for i, row in enumerate(g)]) for s in (1, -1))


def candidates():
    # Rows in (u,v,w), expanding Q_1 = u+v+2w before evaluating heights.
    for j in (1, 2):
        yield 32, ((29, 0, 0), (j, 28, 0), (9, 12, 32))
    for j in (31, 32):
        yield 64, ((59, 0, 0), (3, 55, 0), (j-14, j-8, 2*j))


def millionths(values, denominator):
    return min(values)*10**6 // denominator, -(-max(values)*10**6 // denominator)


def above(t, bound):
    """Is h(iu+jv+kw) - bound*k^2 positive definite at these six heights?"""
    return positive([[a-2*UNIT*bound*(i == j == 2) for j, a in enumerate(row)]
                     for i, row in enumerate(matrix(t, BASIS))])


def report(corners):
    assert len(corners) == 64
    for t in corners:
        # For each nonzero (i,j,k), height(iu+jv+kw) > k^2.
        assert above(t, 1)
    upper = max(height(t, (9, 12, 32)) for t in corners)
    assert upper*63**2 < UNIT*32**2*64**2
    print("1 < s^2 <=", upper, "/", UNIT*32**2, "< (64/63)^2")
    print("31.5 < 32/s < 32. The unique nearest integer is 32.")
    for scale, rows in candidates():
        print("Scale", scale, "rows", rows)
        denominator = 2*UNIT*scale**2
        matrices = [matrix(t, rows) for t in corners]
        for i, j in combinations(range(3), 2):
            lo, hi = millionths([g[i][j] for g in matrices], denominator)
            print("  Pair", i+1, j+1, "in millionths of the normalized Gram entry", lo, hi)
            assert lo > 0 or hi < 0
        assert all(within(g, denominator) for g in matrices)
        print("  Both matrix inequalities hold at all 64 corners. Relative error < 3/80.")


def separate_tests(error, bound=BUDGET):
    """Rohn's tests if the six final symmetric entries range separately."""
    for sign in (1, -1):
        for y, z in product((1, -1), repeat=2):
            s = (1, y, z)
            # Minimize for the signs of the test vector. Its negation
            # makes the same choices. The two triangles must agree.
            yield sign, s, tuple(tuple(
                bound*(i == j) + sign*(e.lo if sign*s[i]*s[j] > 0 else e.hi)
                for j, e in enumerate(row)) for i, row in enumerate(error))


def cost(g, sign):
    """Trace against I + sign*(E23+E32)/2 for a symmetric Gram matrix."""
    return sum(g[i][i] for i in range(3)) + sign*g[1][2]


def paired(t, positions):
    """Price the ordered pairs of u,-u,v,-v with distances on a line.

    The two unit arrows have inner product t. This tests the finite
    formula for Paired, without constructing any flags.
    """
    if len(positions) != 4 or abs(t) > 1:
        raise ValueError("four positions and an inner product in [-1,1] required")
    arrows = ((1, 0), (-1, 0), (0, 1), (0, -1))

    def distance(x, y):
        i, j = x[0]-y[0], x[1]-y[1]
        return i*i + j*j + 2*t*i*j

    weights = [[distance(x, y) for y in arrows] for x in arrows]
    bill = sum(w*(x-y)**2 for row, x in zip(weights, positions)
               for w, y in zip(row, positions))
    return tuple(map(sum, weights)), F(bill, 4)


def intervals(gram):
    from gram_height import Gram, Interval
    return Gram(*(Interval(F(a, UNIT), F(b, UNIT)) for a, b in gram))


def compare(gram, corners):
    from three_labels import entries

    g = intervals(gram)
    x = (1, 1, 5)
    for scale, rows in candidates():
        if scale != 64:
            continue
        # Convert back to (u,v,Q_1) for the original interval calculation.
        basis = tuple((i-k//2, j-k//2, k//2) for i, j, k in rows)
        tests = list(separate_tests(entries(g, 2, basis, scale)))
        print("Last coefficient", basis[2][2])
        print("  Separate entry box passes 3/80:", all(positive(m) for _, _, m in tests))
        m = tests[0][2]  # plus sign and (+,+,+)
        print("  Lower test at (1,1,5):", sum(
            a*b*c for a, row in zip(x, m) for b, c in zip(row, x)))
        matrices = [matrix(t, rows) for t in corners]
        print("  Shared heights pass 3/80:", all(within(h, 2*UNIT*scale**2) for h in matrices))
        contrast = [cost(h, 1) - cost(h, -1) for h in matrices]
        print("  Cost difference in millionths:", *millionths(contrast, 2*UNIT*scale**2))
    for t in (0, F(1, 32)):
        totals, bill = paired(t, (1, -1, 1, -1))
        print("Inner product", t, "row totals", *totals, "weighted sum", bill)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run without -O to enable the checks")
    gram = gram_line()
    corners = list(product(*height_box(gram)))
    if args.compare:
        compare(gram, corners)
    else:
        report(corners)
