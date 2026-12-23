"""Same net reading, different largest terms. Use exact signed rows throughout."""
from fractions import Fraction as F
from itertools import permutations

from chebyshev import error, steps
from point_value import centre


def peaks(row):
    high = max(map(abs, row.values()))
    return tuple(i for i in row if abs(row[i]) == high)


def wager():
    sites = [(0, F(5, 16)), (1, F(15, 16)), (2, -F(5, 16)), (3, F(1, 16))]
    for k in range(4):
        assert sum(w*x**k for x, w in sites) == F(1, 2)**k
    rates = tuple(16*r for _, r in steps(sites, F(1, 2))[1:])
    for bag in permutations((35, 25, 5)):
        runs = (58,)+bag
        prices = {i: c*d for i, (c, d) in enumerate(zip(rates, runs), 1)}
        yield runs, prices


def folded(m):
    """Return every nonconstant cut in units of the signed central weight.

    Key j is the closed interval of radius j/m, 'P' ends at the probe.
    Along increasing s they occur in the order P, m-1, ..., 0.
    """
    if type(m) is not int or m < 1:
        raise ValueError("positive integral half-degree required")
    a = F(2*m-1, 2)
    ratios = [F(1)]
    response = {0: F(1)}
    for j in range(1, m+1):
        ratios.append(ratios[-1]*F(m-j+1, m+j))
        pair = 2*(-1)**j*ratios[-1]*a*a/(a*a-j*j)
        if j < m:
            response[j] = response[j-1]+pair
        else:
            response['P'] = -pair
    # The two original end sites are outside the probe cut.
    def value(j):
        return m*m/(m*m+25*F(j)**2)
    increments = {j: value(j)-value(min(j+1, a)) for j in range(m)}
    increments['P'] = value(a)-value(m)
    return response, increments


def ledger(m):
    rates, increments = folded(m)
    prices = {j: rates[j]*increments[j] for j in rates}
    weight = (-1)**(m+1)*centre(2*m)
    return rates, prices, weight


def bound(m):
    """K in the comparison with the unmodified binomial tails."""
    t, d, total = F(1), F(1), F(0)
    for j in range(1, m):
        new = F((2*m-1)**2, (2*m-1)**2-4*j*j)
        total += t*(new-d)
        d = new
        t *= F(m-j, m+j)
    return total


def bracket(x, scale=10**6):
    return str((x*scale//1, -(-x*scale//1)))


def main():
    print("rises | charges times 16 | net times 16 | all largest cuts")
    for rows, prices in wager():
        print(rows, tuple(map(int, prices.values())), int(sum(prices.values())), peaks(prices))
    print("half-degree | worst unit | largest charge | m(1-s) = 2 j^2/m")
    print("last two columns enclose the absolute normalized charge and K, in millionths")
    for m in (*range(1, 21), 24, 32, 48, 64, 128, 256, 512, 1024, 2048):
        rates, prices, weight = ledger(m)
        assert weight*sum(prices.values()) == error(2*m, 1-F(1, 2*m))
        print(m, peaks(rates), peaks(prices),
              [str(F(2*j*j, m)) if j != 'P' else 'P' for j in peaks(prices)],
              bracket(max(map(abs, prices.values()))), bracket(bound(m)))


if __name__ == '__main__':
    main()
