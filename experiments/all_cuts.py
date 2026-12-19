"""Enclose two tails throughout each cell. See notes/cuts.md."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import groupby
from math import factorial

import four
import row
from companions import S, ceil, exp_poly, fourier, power
from first_cut import SIZE, SCALE
from height import bounds

DEGREE = 8


def series(coeffs, a, b, *, derivative=False):
    """Enclose B and P, or P and -P' when checking the density itself."""
    m, h = (a+b)/2, (b-a)/2
    count = ceil(32/a)
    assert 0 < a <= b < 128 and 2*h < m and count < len(coeffs)
    # A constant interval for exp(-m) suffices for all Taylor coefficients.
    low, high = power(exp_poly(m/128, 19)//1, ceil(exp_poly(m/128, 18)), 128)
    assert 0 <= low <= high <= S
    size = DEGREE+2+int(derivative)
    left, right = [0]*size, [0]*size
    l = u = S
    for n in range(1, count+1):
        l, u = l*low//S, (u*high+S-1)//S
        c = coeffs[n]
        p, q = min(c*l, c*u)//n, -(-max(c*l, c*u)//n)
        for j in range(size):
            left[j] += p
            right[j] += q
            p, q = p*n, q*n

    # Geometric remainders for both series, since exp(-32) < 2^-45.
    tail = 2*(1+1/a)/2**45
    taylor = (2*h/m)**(DEGREE+1)*4/m
    errors = [tail+taylor, tail*(count+1+1/a)+2*taylor/m]
    if derivative:
        # The extra factor of n costs the second moment of a geometric sum.
        first = count+1
        errors.append(tail*(first**2+2*first/a+2*(1+1/a)**2)
                      + 2*taylor/m*(1+4/m))
    boxes = []
    for offset in range(len(errors)-2, len(errors)):
        # First sum the signed coefficients, then bound their variation.
        radius = sum(max(abs(left[j+offset]), abs(right[j+offset]))*h**j/factorial(j)
                     for j in range(1, DEGREE+1))/S + errors[offset]
        boxes.append((F(left[offset], S)-radius, F(right[offset], S)+radius))
    return boxes


def encloser(coeffs, conductor):
    c, d = bounds(conductor)[:2]

    @lru_cache(None)
    def base(lo, hi):
        # Reflection makes T odd and dT/dv even in v=log(k).
        if hi <= 1 and lo < 1:
            (l, r), deriv = base(1/hi, 1/lo)
            return (-r, -l), deriv
        assert 1 <= lo <= hi
        a = F(c*lo*S//1, S)
        b = F(ceil(d*hi*S), S)
        value, other = series(coeffs, a, b)
        slope = [-t*p for t in (a, b) for p in other]
        return value, (min(slope), max(slope))

    def both(lo, hi, units):
        left, right = F(lo), F(hi)
        middle = base(left, right)
        if not units:
            return middle
        low, high = base(left/5, right/5), base(5*left, 5*right)
        return [tuple(4*a+12*b+4*c for a,b,c in zip(*boxes))
                for boxes in zip(low, middle, high)]

    return both


MARKS = (1, 2, 4, 5, 10, 20, 24, 25, 50, 100, 125, 250, 500, 625)


def cover(box, units, steps=32, *, marks=MARKS, base_end=125):
    """Use exact adjacent endpoints. Each interval includes both ends."""
    stop = base_end*(5 if units else 1)
    for start, end in zip(marks, marks[1:]):
        if start >= stop:
            break
        width = F(end-start, steps)
        for j in range(steps):
            left = start+j*width
            right = left+width
            (l,h), (p,q) = box(left, right, units)
            if l > 0:
                tag, margin = "positive", l
            elif h < 0:
                tag, margin = "negative", -h
            elif p > 0:
                tag, margin = "increasing", p
            elif q < 0:
                tag, margin = "decreasing", -q
            else:
                tag, margin = "unresolved", F(0)
            yield tag, left, right, margin


def run():
    print("sign +1, degree", DEGREE, "margin lower bounds in trillionths")
    data = {}
    for n in (four.N, row.N):
        if n == four.N:
            coeffs = fourier(four.C, SIZE, 1, {2: four.curve()})
        else:
            coeffs = row.coefficients(SIZE, row.local())
        assert coeffs[1] == 1 and coeffs[5] == -4 and 125*bounds(n)[0] > F(3, 2)
        box = encloser(coeffs, n)
        for units in (False, True):
            print("N", n, "units" if units else "base")
            cells = list(cover(box, units))
            data[n, units] = cells
            for label, group in groupby(cells, key=lambda item: item[0]):
                part = list(group)
                print(label, part[0][1], part[-1][2], "cells", len(part),
                      "margin", min(t[3] for t in part)*SCALE//1)
    return data


if __name__ == "__main__":
    run()
