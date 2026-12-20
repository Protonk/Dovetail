"""Round three vectors together and certify every combination by a row sum."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, isqrt

from crossings import UNKNOWN
from gram_height import Interval, enclose
from which_ten import det


def scalar(x):
    return Interval(F(x),F(x))


def root(interval, unit=10**12):
    """Enclose both square roots by integer square tests in 1/unit."""
    if interval.lo <= 0:
        raise ValueError("positive lower bound required")
    a = isqrt(floor(interval.lo*unit**2))
    b = isqrt(floor(interval.hi*unit**2))+1
    return Interval(F(a,unit),F(b,unit))


def nearest(interval):
    k = floor(interval.lo + F(1,2))
    if k-F(1,2) < interval.lo and interval.hi < k+F(1,2):
        return k
    return UNKNOWN


def frame(g,t):
    """Rows are unit vectors in coordinates (u, v, u+v+t w), t positive."""
    if t <= 0:
        raise ValueError("positive displacement required")
    a,b,c,d,e = g.a,g.b,g.c,g.d,g.e
    area2 = g.plane()
    alpha = (d*c-b*e).over(area2)
    beta = (a*e-b*c).over(area2)
    coeff = scalar(F(1,t))
    rows = ((scalar(1), scalar(0), scalar(0)),
            (b.over(a).scale(-1), scalar(1), scalar(0)),
            ((alpha+coeff).scale(-1), (beta+coeff).scale(-1), coeff))
    lengths = (root(a),root(area2.over(a)),root(g.normal2()))
    return tuple(tuple(x.over(s) for x in row) for row,s in zip(rows,lengths))


def rounded(rows,scale):
    return tuple(tuple(nearest(x.scale(scale)) for x in row) for row in rows)


def candidates(rows,scale):
    """Keep all nearest integers allowed by the intervals, including ties."""
    def options(x):
        return range(ceil(scale*x.lo-F(1,2)),floor(scale*x.hi+F(1,2))+1)
    return product(*(product(*(options(x) for x in row)) for row in rows))


def entries(g,t,rows,scale):
    """Normalized Gram matrix minus the identity, with outward bounds."""
    # Convert back into the basis whose Gram entries were enclosed.
    vectors = [(x+z,y+z,t*z) for x,y,z in rows]
    matrix = ((g.a,g.b,g.c),(g.b,g.d,g.e),(g.c,g.e,g.f))

    def entry(i,j):
        product = sum((matrix[h][k].scale(x*y) for h,x in enumerate(vectors[i])
                       for k,y in enumerate(vectors[j])),scalar(0))
        return product.scale(F(1,scale**2)) - scalar(int(i==j))

    return tuple(tuple(entry(i,j) for j in range(3)) for i in range(3))


def error(g,t,rows,scale):
    """Bound |height(sum v_i a_i)/scale^2 - sum v_i^2| / sum v_i^2."""
    if any(x is UNKNOWN for row in rows for x in row):
        return UNKNOWN
    return max(sum(max(abs(e.lo),abs(e.hi)) for e in row) for row in entries(g,t,rows,scale))


def report():
    g,t = enclose(6),2
    rows = frame(g,t)
    print("T_1 at height stage 6 / R / rows in T_1 / det / error at most (10^-6)")
    for j in range(7):
        scale = 2**j
        a = rounded(rows,scale)
        bound = error(g,t,a,scale)
        if bound is UNKNOWN:
            print(scale,a,"? ?")
        else:
            print(scale,a,det(a),ceil(bound*10**6))


def keep_both():
    g,t = enclose(6),2
    rows = frame(g,t)
    print("Keep all candidate matrices / R / rows in T_1 / det / error at most (10^-6)")
    for j in range(7):
        scale = 2**j
        for a in candidates(rows,scale):
            print(scale,a,det(a),ceil(error(g,t,a,scale)*10**6))


if __name__ == "__main__":
    report()
    keep_both()
