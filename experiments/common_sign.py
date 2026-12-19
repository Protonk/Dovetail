"""One actual quadratic twist on both curves. No choice of independent signs."""
from fractions import Fraction as F

import four
import row
from charles import trace_lines
from companions import S, add_terms, ceil, exp_poly, pi_hi, pi_lo, report, sqrt_box
from reader import prime
from second_digit import checked_coefficients
from small import power

Q = 199
D = -Q
M = 380000


def character(n, q=Q):
    x = pow(n, (q-1)//2, q)
    assert x in (0, 1, q-1)
    return -1 if x == q-1 else x


def suitable(q):
    return (q >= 3 and prime(q) and q*q % 25 == 1 and
            all(character(a, q) == 1 for a in (5, 7, -four.N, -row.N)))


def central(c, conductor):
    assert len(c) == M+1 and character(-conductor) == 1
    twisted = conductor*D*D
    assert twisted % 25 == conductor % 25
    signs = [character(i) for i in range(Q)]
    coefficients = [a*signs[i % Q] for i, a in enumerate(c)]
    l, h = sqrt_box(twisted, twisted)
    lo = exp_poly(2*pi_hi/l, 9)//1
    hi = ceil(exp_poly(2*pi_lo/h, 8))
    assert 0 < lo <= hi < S
    print("N", conductor, "twisted N", twisted, "sign +1, q times", S, lo, hi)
    _, bound = power(lo, hi, M+1)
    tail = F(2*bound, S-hi)
    return report("twisted L(1)/2", *add_terms(coefficients, lo, hi), tail)


def run():
    assert Q % 4 == 3 and D == -Q and suitable(Q)
    assert not any(suitable(q) for q in range(3, Q, 2))
    print("D", D, "M", M, "signs at 2,3,5,7,199", [character(n) for n in (2, 3, 5, 7, Q)])
    first = checked_coefficients(trace_lines(M), size=M)
    second = row.coefficients(M, row.local())
    return central(first, four.N), central(second, row.N)


if __name__ == "__main__":
    run()
