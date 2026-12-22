"""Two further digits on 53771 at 5. See reports/through/digits.md."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from math import comb, gcd

from charles import period
from row import CUBIC, N, coefficients, local
from second_digit import weights_mod
from segments import SIZE, complete, seeds, symbol
from three_fours import v

if not __debug__:
    raise RuntimeError("Run without -O")


def repair(edges, a, m, c):
    """Apply T_p at pa/m. Use only direct paths on the right."""
    answers = {}
    for p in (2, 3, 7, 11, 13, 19, 23, 29):
        assert gcd(p, m*N) == 1
        terms = [symbol(edges, p*a, m), symbol(edges, p*p*a, m)]
        terms.extend(symbol(edges, p*a+j*m, p*m) for j in range(1, p))
        if None not in terms:
            answers[p] = c[p]*terms[0] - sum(terms[1:])
            if len(answers) == 2:
                x, y = answers.values()
                assert x == y, (m, a, answers)
                return x, tuple(answers)
    raise ValueError("fewer than two checks", m, a, answers)


def symbols(edges, m, c):
    z = {a: symbol(edges, a, m) for a in range(1, m) if a % 5}
    missing = [a for a in z if z[a] is None]
    print("denominator", m, "direct failures", len(missing))
    for a in missing:
        z[a], checks = repair(edges, a, m, c)
        print("repair", a, z[a], "via", *checks)
    assert all(z[a] == z[m-a] == z[pow(N*a, -1, m)] for a in z)
    assert sum(z.values()) == 0
    return z


def evaluate(cs, n, u):
    """At t = 25u return the residue and the precision exponent, u a unit."""
    if u % 5 == 0 or n not in (6, 7, 8) or len(cs) != 6 or cs[:2] != [0, 0]:
        raise ValueError("expected a unit and six coefficients with two initial zeros")
    h = min(n-1+4, 10+1, 12)
    return sum(a*(25*u)**i for i, a in enumerate(cs)) % 5**h, h


def census(cs, n):
    width = 5**(n-5)
    values = {}
    for u in range(1, width):
        if u % 5:
            x, h = evaluate(cs, n, u)
            # The normalized series F(25u)/5^8 is integral.
            assert x % 5**8 == 0
            values[u] = min(v(x), h)
    for u in values:
        reflected = (-u*pow(1+25*u, -1, width)) % width
        assert values[u] == values[reflected]
    print("unit modulus", width, "last row is a floor")
    for e in sorted(set(values.values())):
        print("v >=" if e == n+3 else "v =", e, "u", *(u for u in values if values[u] == e))
    for u in (2, -2, 7, 3, 22):
        x, h = evaluate(cs, n, u)
        print("t", 25*u, "residue", x, "mod", 5**h,
              "v" if x else "v >=", min(v(x), h))
    return Counter(values.values())


def stand_in(small, z, ap):
    """From the *old* 3125 masses alone. Re-evaluate those masses mod 5^7.
    The last digit of c2 is chosen to make H(u) = u^2+11 mod 25.
    """
    h, q, beta = 3125, 5**7, 2601
    assert pow(N*pow(6, beta, 5*h), 4, 5*h) == 1
    alpha = next(a for a in range(ap % 5, q, 5) if (a*a-ap*a+5) % q == 0)
    factor = pow(4*alpha**7, -1, q)
    w = []
    for j in range(h):
        xs = [pow(a, h, 5*h)*pow(6, j, 5*h) % (5*h) for a in range(1, 5)]
        w.append(factor*sum(alpha*z[x]-small[x % h] for x in xs) % q)
    beta0 = beta % h
    assert all(w[j] == w[(beta0-j) % h] for j in range(h))
    raw = [sum(t*comb(j, k) for j, t in enumerate(w)) % q for k in range(6)]
    assert raw[0] == 0 and raw[1] % h == 0
    # Subtract P'(0)/h times X^h-1, then add d*T*(X^h-1).
    poly = [0]+[(raw[k]-(raw[1]//h)*comb(h, k)) % q for k in range(1, 6)]
    d = next(i for i in range(5) if (poly[2]+i*h-11*625) % (5*h) == 0)
    for k in range(2, 6):
        poly[k] += d*comb(h, k-1)
    # Average with X^beta P(1/X-1). Keep c5 only mod 5.
    cs = []
    for k in range(6):
        other = sum((-1)**j*comb(beta-j, k-j)*poly[j] for j in range(2, k+1))
        cs.append((poly[k]+other)*pow(2, -1, q) % (q if k < 5 else 5))
    assert [x % h for x in cs[:5]] == [0, 0, 625, 1250, 2401]
    print("old masses only, raw 0..5 mod", q, *raw, "d", d)
    print("stand-in 0..4 mod", q, *cs[:5], "c5 mod 5", cs[5])
    print("stand-in test valuations", *(v(evaluate(cs, 8, u)[0]) for u in (2, -2, 7, 3, 22)))
    return cs, d


def coordinate(mock, d):
    """Locate the parameter giving a root at u mod 125, using old data.
    K(25u)/5^9 = u^2 mod 25 for the correction K in the report.
    """
    result = {}
    for u in range(1, 125):
        if u % 5 in (2, 3):
            x, _ = evaluate(mock, 8, u)
            assert x % 5**9 == 0
            result[u] = (d-(x//5**9)*pow(u, -2, 25)) % 25
    for side in (2, 3):
        us = list(range(side, 125, 5))
        assert sorted(result[u] for u in us) == list(range(25))
        assert all(v(result[u]-result[w])+1 == v(u-w) for u in us for w in us)
        print("root parameter mod 25 for u =", side, "+ 5j", *(result[u] for u in us))
    assert all(result[-u*pow(1+25*u, -1, 125) % 125] == e for u, e in result.items())
    return result


def read_parameter(table, cs, n):
    """Test one parameter against every named site, without moving the sites."""
    q = 5**(n-6)
    possible = []
    for e in range(q):
        if all(min(n+3, 9+v(e-r)) == min(n+3, v(evaluate(cs, n, u)[0]))
               for u, r in table.items()):
            possible.append(e)
    ans, = possible
    print("actual valuation parameter", ans, "mod", q)
    return ans


def match(source, target, n):
    """A compatible bijection commuting with reflection, at one precision."""
    width = 5**(n-5)
    units = [u for u in range(width) if u % 5]

    def roots(cs):
        return [u for u in units if evaluate(cs, n, u)[0] == 0]

    def reflect(u):
        return -u*pow(1+25*u, -1, width) % width

    left, right = roots(source), roots(target)
    assert len(left) == len(right) == 2
    a, = (u for u in left if u % 5 == 2)
    b, = (u for u in right if u % 5 == 2)
    print("match mod", width, "stand-in", *left, "actual", *right, "shift", (b-a) % width)
    out = {}
    for u in units:
        if u % 5 == 2:
            out[u] = (u+b-a) % width
        elif u % 5 == 3:
            out[u] = reflect(reflect(u)+b-a)
        else:
            out[u] = u
    assert sorted(out.values()) == units
    for u, w in out.items():
        assert reflect(w) == out[reflect(u)]
        assert v(evaluate(source, n, u)[0]) == v(evaluate(target, n, w)[0])
    return out


def run():
    with redirect_stdout(StringIO()):
        c = coefficients(SIZE, local())
        edges = complete(seeds(c, period(CUBIC, (-25, 5, 17))), c[2])
    print("N", N, "sign +1, a5", c[5], "edges", len(edges))
    small, prev = (symbols(edges, m, c) for m in (625, 3125))
    old = weights_mod(5, 5, small, prev, c[5])
    rows = []
    for n in (6, 7, 8):
        m, h = 5**n, 5**(n-1)
        z = symbols(edges, m, c)
        for a, x in prev.items():
            assert sum(z[a+i*h] for i in range(5)) == c[5]*x - small[a % (h//5)]
        w = weights_mod(5, n, prev, z, c[5])
        assert [sum(w[j::len(old)]) % len(old) for j in range(len(old))] == old
        cs = [sum(t*comb(j, k) for j, t in enumerate(w)) % (h if k < 5 else 5)
              for k in range(6)]
        print("coefficients 0..4 mod", h, *cs[:5], "c5 mod 5", cs[5])
        assert cs[:2] == [0, 0] and cs[2] % 3125 == 625
        assert cs[3] % 125 == 0 and cs[4] % 5 == 1
        if n == 6:
            mock, d = stand_in(prev, z, c[5])
            table = coordinate(mock, d)
        read_parameter(table, cs, n)
        pairing = match(mock, cs, n)
        if n > 6:
            width = 5**(n-6)
            assert all(y % width == prior[x % width] for x, y in pairing.items())
        prior = pairing
        rows.append((cs, census(cs, n)))
        small, prev, old = prev, z, w
    return rows


if __name__ == "__main__":
    run()
