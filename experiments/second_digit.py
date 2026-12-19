"""Lift the trivial component at 7 one digit. See reports/fable-01/second.md."""
from math import comb
import sys

from charles import C, N, curve, fourier, period, symbols
from companions import count

M = 380_000


def checked_coefficients(lines, *, size=M):
    # Include the multiplicative prime inside the new cutoff.
    q = N//2
    assert size >= q
    if lines is None:
        from reader import prime
        traces = {t: t+1-count(C, t) for t in range(3, size+1, 2) if prime(t)}
    else:
        traces = dict(tuple(map(int, line.split())) for line in lines)
    for t in (3, 5, 7, 71, 197, q, max(traces)):
        assert t+1-count(C, t) == traces[t]
    assert traces[q] == 1
    print("traces", len(traces), "a_117223", traces[q])
    return fourier(C, size, 1, {2: curve(), q: 1}, traces=traces)


def weights_mod(p, n, small, large, ap):
    """Masses at denominator p^n to precision p^(n-1)."""
    assert p in (5, 7) and ap % p and n >= 2
    h = p**(n-1)
    alpha = next(a for a in range(ap % p, h, p) if (a*a-ap*a+p) % h == 0)
    print("unit root mod", h, alpha)
    weights = []
    for j in range(h):
        v = 0
        for a in range(1, p):
            x = pow(a, h, p*h)*pow(1+p, j, p*h) % (p*h)
            v += alpha*large[x]-small[x % h]
        weights.append(v*pow(4*alpha**(n+1), -1, h) % h)
    return weights


def calculate(c):
    omega = period()
    small = symbols(c, 49, omega)
    large = symbols(c, 343, omega)
    for a in small:
        assert sum(large[a+49*i] for i in range(7)) == c[7]*small[a]  # z(a/7) = 0
    weights = weights_mod(7, 3, small, large, c[7])
    sums = [sum(weights[j::7]) % 49 for j in range(7)]
    print("weights mod 49", weights)
    print("grouped mod 49", sums)
    print("coefficients mod 49", [sum(w*comb(j, k) for j,w in enumerate(weights)) % 49
                                  for k in range(7)])
    return small, large, weights


if __name__ == "__main__":
    calculate(checked_coefficients(sys.stdin))
