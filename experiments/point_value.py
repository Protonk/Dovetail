"""At one probe, compare projection and sampling on two versions of one jump."""
from fractions import Fraction as F
from math import comb

from chebyshev import account, interval, pi_bounds, steps, weights


def projection(n, x):
    """Chebyshev projection of either step, through degree n-1."""
    if n <= 0 or n % 2:
        raise ValueError("positive even n required")
    c, d, total = 1, x, F(0)
    for j in range(1, n):
        if j % 2:
            total += F(2*(-1)**(j//2), j)*d
        c, d = d, 2*x*d-c
    return sorted(F(1, 2)+total/p for p in pi_bounds())


def centre(n):
    if n <= 0 or n % 2:
        raise ValueError("positive even n required")
    return F(comb(2*n, n)*comb(n, n//2), 4**n*(n-1))


def pair(n):
    x = 1-F(1, n)
    row = weights(n, x)
    cuts = steps(row, x)
    a = account(cuts, lambda t: int(t > 0))
    b = account(cuts, lambda t: int(t >= 0))
    assert b-a == dict(row)[0] and abs(b-a) == centre(n)
    return projection(n, x), a, b


def main():
    print("n, projection, strict and inclusive interpolation errors, unmarked radius")
    for n in (8, 16, 32, 64):
        p, a, b = pair(n)
        print(n, interval(p), *(interval((v, v)) for v in (a, b, abs(a-b)/2)))


if __name__ == '__main__':
    main()
