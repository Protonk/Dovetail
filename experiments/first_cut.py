"""Signed zeroth-moment tails on two files. Protocol in notes/first-cut-input.md."""
from fractions import Fraction as F
from functools import lru_cache

import four
import row
from companions import S, add_terms, ceil, exp_poly, fourier, power
from height import bounds

SIZE = 3200
CUTS = (*range(2, 26), 125)
SCALE = 10**12


def base_tail(coeffs, conductor):
    """T(k) is the integral of H from log(k) to infinity, with tail radius."""
    cl, ch = bounds(conductor)[:2]

    @lru_cache(None)
    def tail(k):
        assert k > 0
        if k == 1:
            return F(0), F(0), F(0)
        if k < 1:
            lo, hi, error = tail(1/k)
            return -hi, -lo, error
        left = exp_poly(ch*k/32, 19)//1
        right = ceil(exp_poly(cl*k/32, 18))
        low, high = power(left, right, 32)
        assert 0 < low <= high < S
        a, b = add_terms(coeffs, low, high)
        q = F(high, S)
        error = 2*F(ceil(q**len(coeffs)*S), S)/(1-q)
        return a-error, b+error, error

    return tail


def unit_tail(tail, k):
    """Use the positive 4,12,4 combination after shifting the lower limits."""
    pieces = (tail(F(k, 5)), tail(F(k)), tail(5*F(k)))
    return tuple(4*a+12*b+4*c for a, b, c in zip(*pieces))


def display(box):
    a, b, radius = box
    assert a <= b and radius >= 0
    return a*SCALE//1, ceil(b*SCALE), ceil(radius*SCALE)


def run():
    print("sign +1, coefficients through", SIZE, "scale", SCALE)
    print("k | base lower upper tail | units lower upper tail (tails included)")
    results = {}
    for n in (four.N, row.N):
        if n == four.N:
            coeffs = fourier(four.C, SIZE, 1, {2: four.curve()})
        else:
            coeffs = row.coefficients(SIZE, row.local())
        assert coeffs[1] == 1 and coeffs[5] == -4
        print("N", n)
        tail = base_tail(coeffs, n)
        results[n] = {}
        for k in CUTS:
            base, units = display(tail(F(k))), display(unit_tail(tail, k))
            print(k, "|", *base, "|", *units)
            results[n][k] = base, units
    return results


if __name__ == "__main__":
    run()
