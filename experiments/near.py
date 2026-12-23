"""Replay the two histories, all cuts and the two independent rulers."""
from fractions import Fraction as F

import chebyshev
from cut_prices import peaks
from near_packet import G, pair, radii, value
from point_value import centre


def row(m):
    """Compute the Lean row using successive t's, retaining the signs.
    P is an additional cut, not a central interval of radius one.
    """
    if type(m) is not int or m < 1:
        raise ValueError("positive integral half-degree required")
    a = (2*m-1)**2
    t = v = F(1)
    raw = {0: v}
    proxy = {0: t}
    for j in range(1, m):
        u = t*F(m-j, m+j)
        v = (t+u)*F(a, a-4*j*j)-v
        raw[j] = (-1)**j*v
        proxy[j] = (2*j+1)*u
        t = u
    raw['P'] = (-1)**m*t*F(a, 4*m-1)
    proxy['P'] = F(0)
    return raw, proxy


def charges(u, xs, f):
    assert len(xs) == len(u)+1
    heights = [f(x) for x in xs]
    return {j: u[j]*(a-b) for j, a, b in zip(u, heights, heights[1:])}


def margin(p):
    return max(abs(x) for j, x in p.items() if j != 0)-abs(p[0])


def changed(p, delta):
    """Only the rightmost rise changes. Its signed unit price is one."""
    assert p[0] >= 0 and delta >= 0
    q = p.copy()
    q[0] += delta
    return q


def point(upto):
    for m in range(1, upto+1):
        u, _ = row(m)
        xs = radii(m)
        p = charges(u, xs, chebyshev.runge)
        delta = F(1, 100)
        q = changed(p, delta)
        assert max(chebyshev.runge(a)-chebyshev.runge(b)
                   for a, b in zip(xs, xs[1:])) <= F(5, m)
        yield m, peaks(p), peaks(q), margin(p)


def bracket(x):
    return x*10**8//1, -(-x*10**8//1)


def histories():
    print("All half-degrees 1..500. Noncentral lead in units of 1e-8, rounded out.")
    print("m | original | revised | lead")
    same, least = [], None
    for m, a, b, gap in point(500):
        if a == b:
            same.append(m)
        if m in (1, 2, 8, 9, 64, 128, 138, 139, 140, 141, 160, 256, 500):
            print(m, a, b, bracket(gap))
        if m >= 9 and m <= 139:
            least = min(least or (gap, m), (gap, m))
        if m >= 140:
            assert b == (0,) and 0 not in a
    assert same == list(range(1, 140))
    print("same exactly 1..139. Smallest lead from 9 through 139 at", least[1], bracket(least[0]))


def flat(x):
    return 1-max(F(0), x*x-F(1, 4))


def profiles():
    f, _, _, _ = pair(2, 5, F(1, 32))
    print("m | reference | Runge | powers 1,2,3,4,6 | flat | masked | exact net for masked")
    for m in (1, 2, 3, 4, 8, 9, 10, 11, 16, 32, 64, 128, 256, 512, 1024, 2048):
        u, ref = row(m)
        xs = radii(m)
        bills = [charges(u, xs, func) for func in
                 [chebyshev.runge, *(lambda x, e=e: 1-x**e for e in (1, 2, 3, 4, 6)),
                  flat, lambda x: value(f, x*x)]]
        for i, degree in ((2, 2), (4, 4), (5, 6), (7, 22)):
            if 2*m >= degree:
                assert sum(bills[i].values()) == 0
        assert sum(bills[0].values())*((-1)**(m+1)*centre(2*m)) == chebyshev.error(2*m, xs[-2])
        print(m, peaks(ref), *map(peaks, bills), sum(bills[7].values()) == 0)
        if m == 3:
            print("First differing sample, radius 1/3. F G", value(f, F(1, 9)), value(G, F(1, 9)))


def rulers():
    print("n | crest indices N=n, N=n² | strips | rise | bounds on squared paper distance")
    for n in (4, 8, 16, 32):
        for count in (n, n*n):
            z = F(8*count, n**3)
            lo, hi = (z*z+F(c*count, n*n)**2 for c in (27, 30))
            print(n, 1, n, count, z, lo, hi)


def return_trip():
    f, _, _, _ = pair(2, 5, F(1, 32))
    for m in range(1, 129):
        raw, _ = row(m)
        xs = radii(m)
        first, second = (charges(raw, xs, lambda x: value(a, x*x)) for a in (f, G))
        yield m, peaks(first), peaks(second), sum(first.values()) == sum(second.values())


def replay_return():
    for entry in return_trip():
        print(*entry)


def main():
    histories()
    profiles()
    rulers()


if __name__ == '__main__':
    main()
