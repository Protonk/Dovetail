"""Negative controls on the analytic tail, filter and coverage statistic."""
from fractions import Fraction as F
from math import isqrt
from small import coefficients, add_terms, ceil, S


def bad_tail():
    # Narrower bounds than in the three-curve table to resolve a small residual.
    root = isqrt(389*10**30)
    low, high = F(6283185307179586, root+1), F(6283185307179588, root)
    def series(x, n):
        total = 1
        for j in range(n, 0, -1):
            total = 1-x*total/j
        return S*total
    l, u = series(high, 17)//1, ceil(series(low, 16))
    _, c = coefficients(389, 1, -2, 65)
    left, right = add_terms(c, l, u)
    q = F(u, S)
    safe = 2*q**66/(1-q)
    wrong = safe/(66*low-1)
    assert 0 < wrong < left <= right < safe
    print("389a1, M=65, units 10^-12, partial sum",
          (left*10**12//1, ceil(right*10**12)), "safe radius", ceil(safe*10**12),
          "rejected radius", ceil(wrong*10**12))


def weights(p, m):
    # Return the squares and the damped weight. The undamped weight is positive.
    z = p**m
    sech_squared = F(4*z, (z+1)**2)
    undamped_squared = F(1, z)
    damped = F(2, z+1)
    assert damped**2 == undamped_squared*sech_squared
    return damped, undamped_squared


def coverage(starts):
    return [int(i in starts)+int((i-1) % 4 in starts) for i in range(4)]


if __name__ == "__main__":
    bad_tail()
    for p, m in [(2, 1), (3, 2), (5, 3)]:
        print(p, m, "damped, undamped²", *weights(p, m))
    for starts in [{0, 2}, {0, 1}]:
        counts = coverage(starts)
        print("starts mod 4", sorted(starts), "multiplicities", counts, "mean", F(sum(counts), 4))
