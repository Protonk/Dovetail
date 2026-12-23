"""Work from the original grid and its signed Lagrange products."""
from fractions import Fraction as F

import chebyshev
from near_packet import G, pair, value
from near import charges, peaks, row, radii


def direct(m, poly):
    x = 1-F(1, 2*m)
    weights = chebyshev.weights(2*m, x)
    central = dict(weights)[F(0)]
    s = {j: sum(w for a, w in weights if abs(a) <= F(j, m))
         for j in range(m)}
    s['P'] = sum(w for a, w in weights if abs(a) <= x)-1
    readings = [value(poly, a*a) for a, _ in weights]
    prediction = sum(w*z for (_, w), z in zip(weights, readings))
    true = value(poly, x*x)
    heights = [*readings[m:-1], true, readings[-1]]
    bills = {j: price*(a-b) for (j, price), a, b in zip(s.items(), heights, heights[1:])}
    assert sum(bills.values()) == prediction-true
    raw, _ = row(m)
    assert all(s[j] == central*raw[j] for j in s)
    check = charges(raw, radii(m), lambda a: value(poly, a*a))
    assert all(bills[j] == central*check[j] for j in s)
    return bills


def lead(p):
    winner, = peaks(p)
    other = {j: w for j, w in p.items() if j != winner}
    runners = peaks(other)
    r = (1-abs(p[runners[0]]/p[winner]))*10**6
    return winner, runners, (r//1, -(-r//1))


def main():
    f, _, _, _ = pair(2, 5, F(1, 32))
    for eps in (F(1, 8), F(1, 16), F(1, 32)):
        a = pair(2, 5, eps)[0]
        print("epsilon", eps, "F' at z=1/64",
              value(tuple(j*a[j] for j in range(1, len(a))), F(1, 64)))
    print("m | profile | winner | runners-up | relative gap in millionths | sum")
    for m in (63, 64):
        for name, a in (('F', f), ('G', G)):
            p = direct(m, a)
            print(m, name, *lead(p), sum(p.values()))


if __name__ == '__main__':
    main()
