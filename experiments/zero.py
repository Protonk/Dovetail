"""Exact finite checks for notes/zero.md. No curve data are inferred."""
from fractions import Fraction as F
from math import prod


# Stein's sample offsets from s = 1. The functions below are synthetic.
OFFSETS = tuple(F(1, 10**k) for k in (2, 3, 5, 6))


def probes(offsets):
    return {z for t in offsets for z in (t, t+t*t)}


def germ(offsets, epsilon):
    nodes = probes(offsets)
    a = sum(1/u**2 for u in nodes)

    def value(z):
        y = z*z
        correction = (1+a*y)*prod(1-y/u**2 for u in nodes)
        return 9*y*y + epsilon*y*correction

    return value


def estimate(f, t):
    return (f(t+t*t)-f(t))/(t*f(t))


# Rows follow the points in Zagier, p.743. His last two matrices are
# printed in the opposite order. A matrix is stored row by row.
FORMS = ((37, 3, 1), (185, -71, 7), (185, 151, 31))
PRINTED = ((-3, -1, 1, 0), (-77, -31, 5, 2), (34, -7, 5, -1))


def fixed_form(matrix):
    """Coefficients of 37 z (cz+d) - (az+b)."""
    a, b, c, d = matrix
    return 37*c, 37*d-a, -b


def eta_exponent(matrix):
    """Multiplier of eta squared as a power of exp(pi i/6)."""
    a, b, c, d = matrix
    if a*d-b*c != 1:
        raise ValueError("expected determinant one")
    exponent = 0
    while c:
        # Peel off T^q S on the left. The new lower left has size < |c|.
        q = a//c
        exponent += q-3
        a, b, c, d = c, d, q*c-a, q*d-b
    # Remainder is T^b or -T^(-b). The multiplier of -I is -1.
    return (exponent + a*b + (6 if a < 0 else 0)) % 12


def multiply(g, h):
    a, b, c, d = g
    e, f, k, l = h
    return a*e+b*k, a*f+b*l, c*e+d*k, c*f+d*l


def generators():
    """Gamma_0(37) by coset transitions for S and T, including repeats."""
    reps = {None: (1, 0, 0, 1), **{j: (0, -1, 1, j) for j in range(37)}}
    for r in reps.values():
        for s in ((0, -1, 1, 0), (1, 1, 0, 1)):
            h = multiply(r, s)
            c, d = h[2:]
            index = None if c % 37 == 0 else d*pow(c, -1, 37) % 37
            a, b, c, d = reps[index]
            yield multiply(h, (d, -b, -c, a))


def same_multiplier(matrix):
    a, b, c, d = matrix
    return c % 37 == 0 and eta_exponent(matrix) == eta_exponent((a, 37*b, c//37, d))


if __name__ == "__main__":
    four, two = (germ(OFFSETS, e) for e in (0, F(1, 10**9)))
    print("Synthetic orders 4 and 2. Quotients compared before rounding.")
    for t in OFFSETS:
        print(t, estimate(four, t), "same", estimate(four, t) == estimate(two, t))
    t = F(1, 10**12)
    print("Extra probe", t, "nearest integers", round(estimate(four, t)), round(estimate(two, t)))
    print("Point, matching printed matrix, exponent modulo 12")
    for i, form in enumerate(FORMS, 1):
        for j, matrix in enumerate(PRINTED, 1):
            if fixed_form(matrix) == form:
                print(i, j, eta_exponent(matrix))
    print("Matching multipliers on coset transitions", sum(map(same_multiplier, generators())))
