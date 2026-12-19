"""Recover real Manin symbols for 53771 and follow the quadratic term at 5."""
from contextlib import redirect_stdout
from io import StringIO
from math import comb, gcd

from charles import ceil, period, symbol_boxes
from row import CUBIC, N, coefficients, local
from second_digit import weights_mod

BOUND = 115
SIZE = 520*BOUND


def cusp_table(c, m, omega):
    with redirect_stdout(StringIO()):
        boxes = symbol_boxes(c, m, omega, conductor=N)
    z, radius = {}, 0
    for a, (l, h) in boxes.items():
        if ceil(l) != h//1:
            raise ValueError("unresolved symbol", m, a, l, h)
        z[a] = ceil(l)
        radius = max(radius, z[a]-l, h-z[a])
    assert all(z[a] == z[m-a] for a in z)
    return z, radius


def seeds(c, omega):
    # z(0) is zero by the separate central calculation.
    values = {1: {0: 0}}
    for m in range(2, BOUND+1):
        if gcd(m, N) != 1:
            continue
        z, radius = cusp_table(c[:520*m+1], m, omega)
        values[m] = z
        print("m", m, "max distance in millionths <=", ceil(radius*10**6),
              "z(a) for units 1 <= a <= m/2", *(z[a] for a in z if 2*a <= m))
    return values


def put(values, t, value):
    """Negating a denominator preserves a real symbol. Interchanging reverses it."""
    u = pow(t, -1, N)
    for r, x in ((t, value), (u, -value)):
        for s in (r, N-r):
            if values.setdefault(s, x) != x:
                raise ValueError("inconsistent segments", s)


def relations(a2):
    half = pow(2, -1, N)
    for t in range(1, N):
        if gcd(t*(t+1), N) != 1:
            continue
        u = t*pow(t+1, -1, N) % N
        # Split at the mediant. Then apply T_2 to the same oriented edge.
        yield ((1, t), (-1, t+1), (-1, u))
        yield ((a2, t), (-1, 2*t % N), (-1, t*half % N),
               (-1, 2*u % N), (-1, (t+1)*half % N))


def complete(z, a2):
    values = {}
    for b in z:
        for d in z:
            if gcd(b, d) != 1:
                continue
            edge = z[b][pow(d, -1, b)] - z[d][pow(b, -1, d)]
            put(values, b*pow(d, -1, N) % N, edge)
    sizes = [len(values)]
    pending = list(relations(a2))
    while pending:
        rest = []
        for equation in pending:
            missing = [(a, t) for a, t in equation if t not in values]
            if len(missing) > 1:
                rest.append(equation)
                continue
            total = sum(a*values.get(t, 0) for a, t in equation)
            if missing:
                a, t = missing[0]
                assert abs(a) == 1
                put(values, t, -a*total)
            elif total:
                raise ValueError("failed relation", equation)
        if rest and sizes[-1] == len(values):
            raise ValueError("some edges undetermined")
        sizes.append(len(values))
        pending = rest
    assert len(values) == 16*3162
    print("oriented ratios after each pass", sizes)
    return values


def symbol(edges, a, m):
    """Split a/m towards zero, choosing a parent denominator prime to N."""
    total = 0
    while m > 1:
        d = pow(a, -1, m)
        if gcd(d, N) != 1 or (m-d < d and gcd(m-d, N) == 1):
            d = m-d
        if gcd(d, N) != 1:
            return None
        b = (a*d + m//2)//m
        assert 0 < d < m and abs(a*d-b*m) == 1 and gcd(d, N) == 1
        total += edges[m*pow(d, -1, N) % N]
        a, m = b, d
    return total


def extend(edges, tables, n, c):
    m = 5**n
    small, previous = tables[m//25], tables[m//5]
    z = {a: symbol(edges, a, m) for a in range(1, m) if a % 5}
    missing = [a for a in z if z[a] is None]
    for a, x in previous.items():
        lifts = [a+i*(m//5) for i in range(5)]
        unknown = [b for b in lifts if z[b] is None]
        target = c[5]*x-small[a % (m//25)]
        if len(unknown) > 1:
            raise ValueError("unresolved lift", a, unknown)
        if unknown:
            z[unknown[0]] = target-sum(z[b] for b in lifts if z[b] is not None)
        assert sum(z[b] for b in lifts) == target
    # Independent check via T_3 at 3a/m. The j=0 term is z(a/m).
    for a in missing:
        direct = c[3]*symbol(edges, 3*a, m)-symbol(edges, 9*a, m)
        assert z[a] == direct-sum(symbol(edges, 3*a+j*m, 3*m) for j in (1, 2))
    assert all(z[a] == z[m-a] == z[pow(N*a, -1, m)] for a in z)
    assert sum(z.values()) == 0
    print("m", m, "recovered by lift sum", missing)
    tables[m] = z
    w = weights_mod(5, n, previous, z, c[5])
    coeffs = [sum(v*comb(j, k) for j,v in enumerate(w)) % len(w) for k in range(5)]
    print("coefficients mod", len(w), coeffs)
    return w, coeffs


def run(c):
    print("N", N, "sign +1, a2", c[2], "seed denominators through", BOUND)
    omega = period(CUBIC, (-25, 5, 17))
    edges = complete(seeds(c, omega), c[2])
    tables = {}
    for m in (5, 25, 125, 625, 3125):
        z = {a: symbol(edges, a, m) for a in range(1, m) if a % 5}
        assert all(z[a] == z[m-a] == z[pow(N*a, -1, m)] for a in z)
        assert sum(z.values()) == 0
        if m <= 625:
            direct, _ = cusp_table(c, m, omega)
            assert z == direct
            print("direct check", m, len(z), "symbols match")
        tables[m] = z
        if m >= 125:
            for a, x in tables[m//5].items():
                assert sum(z[a+i*(m//5)] for i in range(5)) == c[5]*x-tables[m//25][a % (m//25)]
    w = weights_mod(5, 5, tables[625], tables[3125], c[5])
    coeffs = [sum(v*comb(j, k) for j,v in enumerate(w)) % 625 for k in range(5)]
    print("weights mod 625", w)
    print("coefficients mod 625", coeffs)
    last, coeffs = extend(edges, tables, 6, c)
    assert [sum(last[j::625]) % 625 for j in range(625)] == w
    return w, last, coeffs


if __name__ == "__main__":
    run(coefficients(380000, local()))
