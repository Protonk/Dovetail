"""When do disjoint witnesses give an exact census? No trace or centre input."""
from pathlib import Path

from zero_weights import D, LOG2, archimedean, witness

SCALE = 10**6
N = 234446
FILE = Path(__file__).resolve().parents[1]/"reports/zero-editor/positive.txt"

if not __debug__:
    raise RuntimeError("Run without -O")


def charge(k, scale=SCALE):
    """Lower price for a pair at +/-t, valid on the closed bin."""
    plus, minus = witness(k, scale, 49)
    return max((a+b)//2 for a, b in zip(plus, minus))


def remaining(sites):
    if len(set(sites)) != len(sites) or any(not 0 < k < 80*SCALE for k in sites):
        raise ValueError("need disjoint positive open bins within the price table")
    assert D < LOG2  # LOG2 is itself a lower bound
    upper = archimedean(N, 0)[1]
    residual = upper-sum(map(charge, sites))
    if residual < 0:
        raise ValueError("witnesses already over budget")
    return residual


def band(sites, left, right):
    """Use every closed tenth from left/10 through right/10."""
    if not 0 < left < right <= 800:
        raise ValueError("outside the positive price table")
    r = remaining(sites)
    inside = [k for k in sites if left*SCALE <= 10*k and 10*(k+1) <= right*SCALE]
    minimum, where = min((charge(j, 10), j) for j in range(left, right))
    # Endpoints are on the fine grid. No open witness straddles one.
    return r, minimum, where, inside, minimum > r


def run():
    sites = tuple(map(int, FILE.read_text().split()))
    print("N", N, "upper in trillionths", archimedean(N, 0)[1])
    for length, left, right in ((36, 35, 152), (37, 35, 152), (100, 15, 191),
                                (168, 9, 206), (195, 7, 214)):
        given = sites[:length]
        r, cost, where, inside, exact = band(given, left, right)
        print("given", length, "remaining", r, "simple by individual prices",
              sum(charge(k) > r for k in given))
        print("closed tenths", left, right, "cheapest", where, cost,
              "inside", len(inside), "exact by cover", exact)
    given = sites[:37]
    r, cost, where, inside, exact = band(given, 35, 152)
    print("37 inside", *inside)
    for j in range(35, 152):
        print("tenth", j, charge(j, 10))
    for k in given:
        print("witness", k, charge(k), "duplicate excluded", charge(k) > r)
    print("37 empty [7.6,7.7]", band(given, 76, 77))


if __name__ == "__main__":
    run()
