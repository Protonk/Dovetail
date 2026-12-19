"""Exact coefficients of the weighted lift calculation in notes/unsigned.md."""
import argparse
from itertools import islice
from math import gcd
from pathlib import Path

from companions import count
import four
from reader import prime
import row

NOTES = Path(__file__).resolve().parents[1] / "notes"
CURVES = ((four.N, four.C), (row.N, row.CUBIC))
PATHS = (9, 9, 9, 11, 12)
LIMIT = 380000


def candidates():
    for k in range(250, LIMIT+2, 250):
        for q in (k-1, k+1):
            if q <= LIMIT and prime(q) and all(n % q for n, _ in CURVES):
                yield q


def traces(q):
    return tuple(q+1-count(cubic, q) for _, cubic in CURVES)


def weights(rows):
    """Primitive positive vector in the kernel of both old-moment rows."""
    (a, b, c), (d, e, f) = ([x-2 for x in col] for col in zip(*rows))
    cross = (b*f-c*e, c*d-a*f, a*e-b*d)
    if min(cross) <= 0 <= max(cross):
        raise ValueError("no unique strictly positive ray")
    scale = gcd(*cross)
    return tuple(abs(t)//scale for t in cross)


def symbols(name):
    """Read the isolated exact integers, completing by z_m(a)=z_m(-a)."""
    tables = {}
    for line in (NOTES / name).read_text().splitlines():
        if line.startswith("N "):
            n = int(line.split()[1])
            tables[n] = {}
        elif line.startswith("m "):
            m = int(line.split()[1])
            tables[n][m] = {}
        elif " in " in line and " -> " in line:
            a = int(line.split()[0])
            val = int(line.split()[-1])
            assert 0 < a < m-a and a % 5 and a not in tables[n][m]
            tables[n][m][a] = tables[n][m][m-a] = val
    for table in tables.values():
        for m, z in table.items():
            assert set(z) == {j for j in range(m) if j % 5}
    return tables


def aggregate(z, m):
    return sum(z[a+125*j] for a in PATHS for j in range(m//125))


def advance(u, v):
    return -4*v - 5*u


def square_numerator(b, c, d):
    return d*d - 11*c*c + 55*b*b


def run():
    qs = list(islice(candidates(), 3))
    table = [traces(q) for q in qs]
    w = weights(table)
    print("prime, traces on Stein and 53771, multiplicity")
    for q, pair, m in zip(qs, table, w):
        print(q, *pair, m)
    print("K = sum of multiplicity times log(prime)^2")
    records = symbols("quadratic-run.txt")
    for (n, cubic), col in zip(CURVES, zip(*table)):
        assert 6-count(cubic, 5) == -4
        factor = sum(a*(b-2) for a, b in zip(w, col))
        assert factor == 0
        z = records[n]
        print("N", n, "old second moment multiplier", factor)
        for m in (25, 125):
            print("m", m, "at 9 11 12", *(z[m][a] for a in (9, 11, 12)))
        lower = sum(z[25][a] for a in PATHS)
        first = aggregate(z[125], 125)
        seq = [first, -4*first-lower]
        for _ in range(2):
            seq.append(advance(*seq[-2:]))
        if n == row.N:
            assert aggregate(symbols("deeper-run.txt")[n][625], 625) == seq[1]
        print("lower", lower, "T_0 through T_3", *seq)
        print("unsigned weighted returns 1 through 3 in units of 2K", *map(abs, seq[1:]))
        num = square_numerator(*map(abs, seq[1:]))
        assert num == 125*first**2
        print("125 T_0^2", num)
        print("anchor at 12/25 in units of K", -2*z[25][12])
    # Full unit sums at 5,25,... in units of 8x/Omega+. These are multipliers.
    factors = [-4-2, (-4-1)**2-5]
    for _ in range(3):
        factors.append(advance(*factors[-2:]))
    print("full second moment multipliers at 5 through 3125", *factors)
    print("two offsets in units of x/Omega+", 5*8*factors[1], 2*8*factors[2])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", action="store_true", help="recount all eligible primes through 380000")
    if parser.parse_args().scan:
        for prime_q in candidates():
            print(prime_q, *traces(prime_q))
    else:
        run()
