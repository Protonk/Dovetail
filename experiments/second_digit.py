"""Lift the trivial component at 7 one digit. See reports/fable-01/second.md."""
from math import comb
import sys

from charles import C, N, curve, fourier, period, symbols
from companions import count

M = 380_000


def checked_coefficients(lines):
    # Include the multiplicative prime inside the new cutoff.
    q = N//2
    if lines is None:
        from reader import prime
        traces = {t: t+1-count(C, t) for t in range(3, M+1, 2) if prime(t)}
    else:
        traces = dict(tuple(map(int, line.split())) for line in lines)
    for t in (3, 5, 7, 71, 197, q, max(traces)):
        assert t+1-count(C, t) == traces[t]
    assert traces[q] == 1
    print("traces", len(traces), "a_117223", traces[q])
    return fourier(C, M, 1, {2: curve(), q: 1}, traces=traces)


def weights_mod_49(small, large, ap):
    p = 7
    alpha = next(a for a in range(ap % p, p*p, p) if (a*a-ap*a+p) % (p*p) == 0)
    print("unit root mod 49", alpha)
    weights = []
    for j in range(p*p):
        v = 0
        for a in range(1, p):
            x = pow(a, p*p, p**3)*pow(1+p, j, p**3) % p**3
            v += alpha*large[x]-small[x % (p*p)]
        weights.append(v*pow(4*alpha**4, -1, p*p) % (p*p))
    return weights


def calculate(c):
    omega = period()
    small = symbols(c, 49, omega)
    large = symbols(c, 343, omega)
    for a in small:
        assert sum(large[a+49*i] for i in range(7)) == c[7]*small[a]  # z(a/7) = 0
    weights = weights_mod_49(small, large, c[7])
    sums = [sum(weights[j::7]) % 49 for j in range(7)]
    print("weights mod 49", weights)
    print("grouped mod 49", sums)
    print("coefficients mod 49", [sum(w*comb(j, k) for j,w in enumerate(weights)) % 49
                                  for k in range(7)])
    return small, large, weights


if __name__ == "__main__":
    calculate(checked_coefficients(sys.stdin))
