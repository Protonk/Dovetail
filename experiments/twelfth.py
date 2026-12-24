"""Exact folded interpolation charges. Proof of the cutoff in reports/exact-cuts.

The row has half-degree m. Cut m is P. We divide signed responses by the
signed central weight, and compare absolute charges only at the end.
"""
from fractions import Fraction
from math import isqrt

# Target c, upper allowance B, lower allowance C in the two winner bounds.
SHEETS = {"quadratic": (1, 2, 0), "Runge": (1, 2, 25), "quartic": (3, 4, 1)}
CUTOFF = 4096


def cuts(m, full=False):
    """Yield index, signed numerator, denominator, twice the two gap endpoints.

    Store t and v over a common denominator without cancelling. The proof
    excludes every omitted cut, including both shortened gaps, for m >= 100.
    """
    if type(m) is not int or m <= 0:
        raise ValueError("positive integral half-degree required")
    t = v = den = 1
    a = (2*m-1)**2
    cap = m-1 if full or m < 100 else isqrt((3*m+8)//2)
    for j in range(cap+1):
        if j:
            d = a-4*j*j
            v = 2*m*a*t - (m+j)*d*v
            t *= (m-j)*d
            den *= (m+j)*d
        yield j, -v if j % 2 else v, den, 2*j, min(2*j+2, 2*m-1)
    if cap == m-1:
        yield m, (-1)**m * t*a, den*(4*m-1), 2*m-1, 2*m


def bills(m, full=False):
    """Signed charges as numerator/denominator pairs in SHEETS order.

    The positive multipliers of the actual normalized charges are 4m²,
    1/(100m²) and 16m⁴, respectively, even at the two shortened gaps.
    """
    for j, v, den, left, right in cuts(m, full):
        x, y = left*left, right*right
        base = v*(y-x)
        yield j, ((base, den),
                  (base, den*(4*m*m+25*x)*(4*m*m+25*y)),
                  (base*(x+y), den))


def maxima(rows):
    """Keep every tie. The cross products require unbounded integers.

    Already on Runge at m=5, two signed 63-bit operands have product
    4861756219320000000. A wrapping comparison would choose P over zero.
    """
    best = {key: (-1, 1) for key in SHEETS}
    keep = {key: [] for key in SHEETS}
    for j, row in rows:
        row = tuple(row)
        if len(row) != len(SHEETS):
            raise ValueError("one price per sheet required")
        for key, (num, den) in zip(SHEETS, row):
            if type(num) is not int or type(den) is not int or den <= 0:
                raise ValueError("integer prices and positive denominators required")
            a, b = best[key]
            left, right = abs(num)*b, a*den
            if left > right:
                best[key] = abs(num), den
                keep[key] = [j]
            elif left == right:
                keep[key].append(j)
    return keep


def winners(m, full=False):
    return maxima(bills(m, full))


def passes(m, c, j):
    return 12*abs(2*j*j-c*m) <= m


def sweep():
    """Save every winning index on every row before the all-later bound."""
    rows = {}
    for m in range(1, CUTOFF):
        rows[m] = winners(m)
        if m >= 100:
            for key, (c, b, d) in SHEETS.items():
                for j in rows[m][key]:
                    assert 2*j*j < c*m+2*b and 2*(j+1)**2 > c*m-2*d
    return rows


def positions(rows, key, start, stop):
    for m in range(start, stop):
        for j in rows[m][key]:
            yield m, j


def main():
    rows = sweep()
    print("Half-degrees 1..4095. All ties kept. Probe P has index m.")
    print("Through 99 all cuts. From 100 through floor(sqrt((3m+8)/2)).")
    print("m=4", rows[4])
    for key, (c, _, _) in SHEETS.items():
        points = [(Fraction(2*j*j, m), m, j) for m, j in positions(rows, key, 5, 100)]
        lo, hi = min(points), max(points)
        assert ((lo[0] >= 2 and hi[0] <= Fraction(18, 5)) if c == 3
                else (lo[0] >= 0 and hi[0] <= Fraction(8, 7)))
        print(key, "m=5..99, 2j²/m", lo[0], "at", lo[1:], "through", hi[0], "at", hi[1:])
    for key, (c, _, _) in SHEETS.items():
        bad = [(m, j) for m, j in positions(rows, key, 1, CUTOFF) if not passes(m, c, j)]
        ties = [(m, group[key]) for m, group in rows.items() if len(group[key]) > 1]
        m = bad[-1][0]
        print(key, "ties", ties, "failed cuts", len(bad), "last four", bad[-4:])
        print("  first permanently safe m", m+1, "winners", rows[m+1][key])
    return rows


if __name__ == "__main__":
    main()
