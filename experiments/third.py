"""Castella–Hsieh auxiliary factors. Inputs and target fixed in notes/third-input.md."""
from fractions import Fraction as F
from math import gcd

import four
import row
from charles import trace_lines
from common_sign import character
from companions import S, add_terms, ceil, count, exp_poly, pi_hi, pi_lo, report, sqrt_box
from which_ten import prime
from second_digit import checked_coefficients
from small import power

M = 300_000
DISCRIMINANTS = (-31, 5, -155)


def chi(d, n):
    # Quadratic reciprocity, including the value at 2.
    if d == -155:
        return character(n, 31) * character(n, 5)
    if d not in (-31, 5):
        raise ValueError("unexpected discriminant")
    return character(n, abs(d))


def places(n, p):
    """Test splitting and the roots for the first, quadratic character only."""
    if not prime(p) or p <= 3 or gcd(n, p*155) != 1 or chi(-31, p) != 1 or chi(5, p) != -1:
        raise ValueError("require a split candidate with distinct roots, prime to 155N")
    bad = {four.N: (2, 117223), row.N: (17, 3163)}[n]
    assert n == bad[0]*bad[1] and all(prime(q) for q in bad)
    inert, = [q for q in bad if chi(-31, q) == -1]
    return inert


def central(c, n, d):
    if gcd(n, d) != 1 or chi(d, -n) != 1:
        raise ValueError("coprime positive-sign twist required")
    modulus = abs(d)
    signs = [chi(d, i) for i in range(modulus)]
    coeffs = [a*signs[i % modulus] for i, a in enumerate(c)]
    nd = n * d*d
    l, h = sqrt_box(nd, nd)
    lo, hi = exp_poly(2*pi_hi/l, 9)//1, ceil(exp_poly(2*pi_lo/h, 8))
    assert 0 < lo <= hi < S
    _, bound = power(lo, hi, len(c))
    print("D", d, "N_twist", nd, "sign +1, q times", S, lo, hi)
    return report("twisted L(1)/2", *add_terms(coeffs, lo, hi), F(2*bound, S-hi))


def run():
    print("p 7, K discriminant -31, character from 5, M", M)
    assert prime(31) and prime(5) and chi(-31, 5) == 1
    results = {}
    for n, delta, cubic in ((four.N, 2*four.N, four.C), (row.N, 17*row.N, row.CUBIC)):
        q = places(n, 7)
        v = 0
        while delta % q == 0:
            v += 1
            delta //= q
        assert v % 7
        ap = 8-count(cubic, 7)
        assert ap % 7
        r = 5 if n == four.N else 3
        a = r+1-count(cubic, r)
        assert pow(a*a-4*r, 3, 7) == 6
        print("N", n, "inert", q, "valuation", v, "a7", ap,
              "irreducible at", r, "trace", a)
        c = (checked_coefficients(trace_lines(M), size=M) if n == four.N
             else row.coefficients(M, row.local()))
        assert len(c) == M+1
        for d in DISCRIMINANTS:
            results[n, d] = central(c, n, d)
    return results


if __name__ == "__main__":
    run()
