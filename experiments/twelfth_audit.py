"""Independent all-cut check for twelfth.py, including the omitted tails.

Use outward integer bounds on paired binomial weights. No search cutoff,
unimodality assumption, or previous list of winners enters this calculation.
"""
from fractions import Fraction


def responses(m, unit):
    """Doubled cut endpoints and bounds for the absolute signed response.

    p_i = binom(2m,m+i)/binom(2m,m). a = (2m−1)² is the numerator
    of the paired multiplier. Keep the signed cumulative sums before taking abs.
    """
    a = (2*m-1)**2
    p = q = lo = hi = unit
    yield 0, 0, min(2, 2*m-1), lo, hi
    for i in range(1, m+1):
        p = p*(m-i+1)//(m+i)
        q = -((-q*(m-i+1))//(m+i))
        den = abs(a - 4*i*i)
        left = 2*a*p//den
        right = -((-2*a*q)//den)
        if i == m:
            # P omits just the outer pair from a row of total weight zero.
            yield i, 2*m-1, 2*m, left, right
        else:
            if i % 2:
                lo, hi = lo-right, hi-left
            else:
                lo, hi = lo+left, hi+right
            yield i, 2*i, min(2*i+2, 2*m-1), max(0, lo, -hi), max(hi, -lo)


def audit(m, unit=1 << 128):
    """Use exact prices at the small tie. Require separation on every other row."""
    if type(m) is not int or m < 1 or type(unit) is not int or unit < 1:
        raise ValueError("positive integer degree parameter and unit required")
    # At m=1 the pairs through zero and at P have magnitudes 1 and 1/3.
    # The quadratic drops are 1/4 and 3/4, the quartic drops 1/16 and 15/16.
    # Compute all three rows exactly at this small tie.
    if m == 1:
        result = {}
        for key, f in (("quadratic", lambda x: 1-x*x),
                       ("Runge", lambda x: 1/(1+25*x*x)),
                       ("quartic", lambda x: 1-x**4)):
            a, b, c = map(f, (Fraction(0), Fraction(1, 2), Fraction(1)))
            prices = (a-b, (b-c)/3)
            result[key] = [j for j, cost in enumerate(prices) if cost == max(prices)]
        return result
    best = [0, 0, 0]
    possible = [[], [], []]
    num = 4*m**4
    for j, u, v, lo, hi in responses(m, unit):
        x, y = u*u, v*v
        # All three scores in positive units. For Runge use (m²/25)
        # times the charge, so the rounded division retains useful bits.
        a, b = (y-x)*lo, (y-x)*hi
        den = (4*m*m+25*x)*(4*m*m+25*y)
        for k, left, right in ((0, a, b), (1, a*num//den, -((-b*num)//den)),
                               (2, a*(x+y), b*(x+y))):
            if right >= best[k]:
                possible[k].append((j, right))
                best[k] = max(best[k], left)
    result = {}
    for name, high, points in zip(("quadratic", "Runge", "quartic"), best, possible):
        winners = [j for j, right in points if right >= high]
        if len(winners) != 1:
            raise ArithmeticError(f"unresolved {name} at {m}, candidates {winners}")
        result[name] = winners
    return result


if __name__ == "__main__":
    from twelfth import sweep
    rows = sweep()
    for m in range(1, 4096):
        if rows[m] != audit(m):
            raise ArithmeticError(f"disagreement at {m}")
    print("All 4095 rows agree, including both shortened cuts and all ties.")
