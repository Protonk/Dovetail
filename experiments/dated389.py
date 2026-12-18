"""Release already studied 389a1 evidence on the schedule in notes/389.md.

Arithmetic theorems are external. Only their indicated finite inputs are checked.
"""
from fractions import Fraction as F

from reader import prime
from small import ceil, coefficients, enclosure, point_witnesses, rank_cap
from walk import date_pairs

N, A, B = 389, 1, -2
POINTS = [(0,0),(1,0)]


def interval(c, r):
    lo, hi = enclosure(N,c,r)
    pair = (lo*10**6//1,ceil(hi*10**6))
    print(f"  u_{r} in [{pair[0]},{pair[1]}] / 10^6, tails included")
    return pair


def period_floor(sign, central):
    # Positive real period > 1/6, denominator ≤ 24 (external).
    lo, hi = central
    if sign != 1 or not lo <= 0 <= hi or F(2*max(-lo,hi),10**6) >= F(1,144):
        raise ValueError("period argument unavailable")
    return 2


def release():
    """Each tick adds one item. Neither an answer table nor an earlier log is read."""
    print("389a1 (0,1,1,-2,0), new release order, 48 coefficients")
    print("0  Two independent point classes")
    h, k = 2*A, 4*B
    # t=2x gives the Eisenstein cubic t³+h t²+k t+2, discriminant 4Δ.
    assert h%2 == k%2 == 0 and prime(N)
    assert h*h*k*k-4*k**3-8*h**3-108+36*h*k == 4*N
    assert (16*A*A-48*B)%N
    a = point_witnesses(N,A,B,POINTS)
    assert a == 2
    yield (a,None), (None,None)

    print("1  Sign and second coefficient")
    sign, c = coefficients(N,A,B,48)
    print("  sign",sign)
    assert sign == 1 and interval(c,2)[0] > 0
    yield (a,2), (None,None)

    print("2  Constant term")
    central = interval(c,0)
    assert central[0] < 0 < central[1]
    yield (a,2), (None,None)

    print("3  Cubic field and Brumer–Kramer bound")
    cap = rank_cap(N,A,B)
    yield (a,2), (cap,None)

    print("4  Denominator and period bound, even sign")
    yield (a,2), (None,period_floor(sign,central))


def compare(record, *, low_order=False, omit_cap=False):
    reports, extra = zip(*record)
    bounds = {}
    for t,(cap,floor) in enumerate(extra):
        # Low-order theorem implies b≥2 as soon as Alice establishes a≥2.
        if low_order and reports[t][0] >= 2:
            floor = max(floor or 0,2)
        bounds[t] = (None if omit_cap else cap, floor)
    return list(date_pairs(reports,bounds))


def run():
    if not __debug__:
        raise RuntimeError("checks require assertions")
    record = list(release())
    for name,opts in (("period",{}),("low order",dict(low_order=True)),
                      ("without rank cap",dict(omit_cap=True))):
        print(name)
        for t,(a,b),(cap,floor),dates in compare(record,**opts):
            state = "pair open" if dates is None else f"fixed since {dates[0]}, certified at {dates[1]}"
            print(f"  {t}  ({a},{b if b is not None else '-'})  rank cap {cap if cap is not None else '-'}"
                  f"  order floor {floor}  {state}")


if __name__ == "__main__":
    run()
