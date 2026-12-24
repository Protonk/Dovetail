"""Exact smooth-roll decision and the three-sheet pin on the 16-place fold."""
from fractions import Fraction as F


def nonpositive(a, b, d):
    """Sign of a+b sqrt(d) for rational d >= 0, including square d."""
    if not all(type(z) in (int, F) for z in (a, b, d)):
        raise TypeError("use integer or rational coefficients and radicand")
    if d < 0:
        raise ValueError("negative radicand")
    if not b or not d:
        return a <= 0
    if b > 0:
        return a <= 0 and a*a >= d*b*b
    return a <= 0 or a*a <= d*b*b


def first_crossing(n, d):
    """First k in [2,n] with U_(k-1)(1-sqrt(d)) <= 0, or None."""
    if type(n) is not int or n < 2:
        raise ValueError("need n >= 2")
    if type(d) not in (int, F) or not 0 < d < 1:
        raise ValueError("need rational 0 < d < 1")
    a, b, c, e = 1, 0, 2, -2
    for k in range(2, n+1):
        if nonpositive(c, e, d):
            return k
        if k < n:
            a, b, c, e = c, e, 2*(c-d*e)-a, 2*(e-c)-b
    return None


def reaches(n, m, s, radius=6, height=8):
    """Rational s, radius, height. The strip count m is positive and even."""
    if type(n) is not int or n < 3 or type(m) is not int or m <= 0 or m % 2:
        raise ValueError("need n >= 3 and a positive even strip count")
    if not all(type(z) in (int, F) for z in (s, radius, height)):
        raise TypeError("use integers or fractions")
    if radius <= 0 or height <= 0 or s < 0:
        raise ValueError("need positive dimensions and nonnegative length")
    if s < height:
        return False
    d = F(s*s-height*height, (m*radius)**2)
    if d >= 1:
        return True
    if not d:
        return False
    return first_crossing(n, d) is not None


def pin(m, j):
    """Read 2j²/m. Round 64 times this number to even strips, ties earlier."""
    if type(m) is not int or type(j) is not int or not (m > 0 and 0 <= j <= m):
        raise ValueError("invalid half-degree or cut")
    return 2*((128*j*j + m-1)//(2*m))


if __name__ == "__main__":
    from twelfth import winners
    for args in ((9, 12, 9), (3, 2, 10), (8, 2, 10)):
        print(args, "reaches" if reaches(*args) else "short")
    for m in (4, 5, 7, 9, 3266, 3267):
        print("Half-degree", m, {s: [pin(m, j) for j in cuts] for s, cuts in winners(m).items()})
