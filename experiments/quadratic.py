"""Compare the first layers of the ordinary series at 5."""
from math import comb

import four
import row
from charles import period, symbols, trace_lines
from second_digit import checked_coefficients, weights_mod

STEIN_SIZE = 200000
CONTROL_SIZE = 100000
DEEP_SIZE = 380000


def stein_coefficients():
    return checked_coefficients(trace_lines(STEIN_SIZE), size=STEIN_SIZE)


def quadratic(weights, unit=1, shift=0):
    """Evaluate on binom(unit*j+shift, 2) over Z/h."""
    h = len(weights)
    assert h in (5, 25, 125, 625, 3125) and unit % 5
    return sum(w*comb((unit*j+shift) % h, 2) for j,w in enumerate(weights)) % h


def run(c, conductor):
    assert c[5] == -4
    if conductor == four.N:
        assert len(c) > STEIN_SIZE
        c = c[:STEIN_SIZE+1]
        omega = period()
    else:
        assert conductor == row.N and len(c) == CONTROL_SIZE+1
        omega = period(row.CUBIC, (-25, 5, 17))
    print("N", conductor, "M", len(c)-1, "sign +1")
    z5, z25, z125 = (symbols(c, m, omega, conductor=conductor) for m in (5, 25, 125))
    assert sum(z5.values()) == 0
    for a in z25:
        assert sum(z125[a+25*i] for i in range(5)) == c[5]*z25[a]-z5[a % 5]
    w = weights_mod(5, 3, z25, z125, c[5])
    print("weights mod 25", w)
    print("grouped mod 25", [sum(w[j::5]) % 25 for j in range(5)])
    coeffs = [sum(v*comb(j, k) for j,v in enumerate(w)) % 25 for k in range(5)]
    print("coefficients mod 25", coeffs)
    assert coeffs[2] == quadratic(w)
    return w, coeffs


def deeper(c):
    assert len(c) == DEEP_SIZE+1 and c[5] == -4
    omega = period(row.CUBIC, (-25, 5, 17))
    print("N", row.N, "M", len(c)-1, "sign +1")
    z25, z125, z625 = (symbols(c, m, omega, conductor=row.N) for m in (25, 125, 625))
    for a in z125:
        assert sum(z625[a+125*i] for i in range(5)) == c[5]*z125[a]-z25[a % 25]
    w = weights_mod(5, 4, z125, z625, c[5])
    print("weights mod 125", w)
    print("grouped mod 25", [sum(w[j::25]) % 25 for j in range(25)])
    coeffs = [sum(v*comb(j, k) for j,v in enumerate(w)) % 125 for k in range(5)]
    print("coefficients mod 125", coeffs)
    assert coeffs[2] == quadratic(w)
    return w, coeffs


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--deeper", action="store_true")
    if parser.parse_args().deeper:
        deeper(row.coefficients(DEEP_SIZE, row.local()))
    else:
        run(stein_coefficients(), four.N)
        run(row.coefficients(CONTROL_SIZE, row.local()), row.N)
