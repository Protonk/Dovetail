"""Exact checks for Which Prime Did You Use? Only the Python standard library."""

from fractions import Fraction
from itertools import combinations
from math import isqrt


TWELVE = tuple(map(Fraction, (
    "-35/4", "-77/104", "11/74", "-57/20", "29/18", "13/45",
    "-5/3", "-5/24", "24/41", "-17/15", "27/4", "31/37",
)))


def point(t):
    """Homogeneous coordinates with positive last coordinate."""
    a, b = t.numerator, t.denominator
    return b*b - a*a, 2*a*b, b*b + a*a


def reduce_at(t, prime):
    x, y, z = point(t)
    if z % prime == 0:
        raise ValueError(f"no affine reduction for {t} at {prime}")
    inv = pow(z, -1, prime)
    return x*inv % prime, y*inv % prime


def cyclic_order(parameters):
    # The half-angle parameter increases from 0 to +infinity on the
    # upper semicircle, then from -infinity to 0 on the lower one.
    return sorted(range(len(parameters)), key=lambda i: (parameters[i] < 0, parameters[i]))


def collisions(parameters, primes, *, tagged=True):
    """Pairs of different IDs that can produce the same packet before the bit."""
    groups = {}
    for p in primes:
        for i, t in enumerate(parameters):
            xy = reduce_at(t, p)
            key = (p, xy) if tagged else xy
            groups.setdefault(key, set()).add(i)
    return {edge for ids in groups.values() for edge in combinations(sorted(ids), 2)}


def changes(bits, order):
    return [i for i, j in zip(order, order[1:] + order[:1]) if bits[i] != bits[j]]


def price(bits, order):
    return len(changes(bits, order)) // 2


def permitted(bits, edges):
    return all(bits[i] != bits[j] for i, j in edges)


def working_masks(size, edges):
    return [m for m in range(1 << size)
            if all(((m >> i) ^ (m >> j)) & 1 for i, j in edges)]


def marking(mask, size):
    return [bool(mask & (1 << i)) for i in range(size)]


def quartic(t):
    x, y, z = point(t)
    return (x - 2*y) * (x - y) * (3*x - y) * (x + y - z)


def gap_point(t, u):
    """Cut strictly inside the counterclockwise gap t to u."""
    if t >= u:
        return -1, 0, 1  # the gap crosses the west pole
    return point((t + u) / 2)


def line(p, q):
    x, y, z = p
    u, v, w = q
    return y*w - z*v, z*u - x*w, x*v - y*u


def evaluate(lines, t):
    x, y, z = point(t)
    value = 1
    for a, b, c in lines:
        value *= a*x + b*y + c*z
    return value  # positive denominator z ** len(lines) omitted


def realize(parameters, bits):
    """Construct a sign and integer linear factors for distinct circle marks."""
    order = cyclic_order(parameters)
    gaps = [gap_point(parameters[i], parameters[j])
            for i, j in zip(order, order[1:] + order[:1]) if bits[i] != bits[j]]
    lines = [line(p, q) for p, q in zip(gaps[::2], gaps[1::2])]
    sign = 1 if (evaluate(lines, parameters[0]) > 0) == bits[0] else -1
    return sign, lines


def next_prime(n):
    candidate = n + 1
    while any(candidate % i == 0 for i in range(2, isqrt(candidate)+1)):
        candidate += 1
    return candidate


SIX = ((2,5), (4,), (0,3), (1,))
EIGHT = ((0,3), (2,5), (6,1), (4,7))


def family(k, sectors=SIX):
    """One common denominator D = 1 mod pq, with grid spacing < each interval."""
    if k < 1:
        raise ValueError("expected positive k")
    stride = sum(map(len, sectors))
    n = stride*k
    p = next_prime((n//2)**2 + 1)
    q = next_prime(p)
    modulus = p*q
    denominator = 1 + modulus * 2*k
    parameters = [None] * n
    # Increasing t in each unit interval puts the marks in angular order.
    for start, offsets in zip((0,1,-2,-1), sectors):
        size = k * len(offsets)
        for j in range(size):
            block, offset = divmod(j, len(offsets))
            i = stride*block + offsets[offset]
            rp = i // 2
            rq = ((i-1) % n) // 2
            residue = rp + p * ((rq-rp)*pow(p, -1, q) % q)
            lower = Fraction(start*size+j, size)
            upper = lower + Fraction(1, size)
            a = residue + modulus * (1 + (denominator*lower-residue)//modulus)
            t = Fraction(a, denominator)
            assert lower < t < upper
            parameters[i] = t
    return p, q, tuple(parameters)


def check_file(k, p, q, parameters, sectors=SIX):
    """Check the matchings and order from measurements, then evaluate a product."""
    stride = sum(map(len, sectors))
    n = stride*k
    assert len(parameters) == len(set(parameters)) == n
    expected = [stride*j + i for offsets in sectors
                for j in range(k) for i in offsets]
    order = cyclic_order(parameters)
    assert order == expected
    first = collisions(parameters, [p])
    second = collisions(parameters, [q])
    assert first == {(i, i+1) for i in range(0,n,2)}
    assert second == {(0,n-1)} | {(i,i+1) for i in range(1,n-1,2)}
    coords = [point(t) for t in parameters]
    assert all(x*x+y*y == z*z and x*y != 0 for x,y,z in coords)
    for bits, edges in [([x > 0 for x,_,_ in coords], first),
                        ([y > 0 for _,y,_ in coords], second)]:
        assert permitted(bits, edges) and price(bits, order) == 1
    even = [i % 2 == 0 for i in range(n)]
    assert permitted(even, first | second)
    expected_changes = 4*k if sectors == SIX else n
    assert len(changes(even, order)) == expected_changes
    sign, lines = realize(parameters, even)
    assert len(lines) == expected_changes // 2
    assert all(sign*evaluate(lines, t) * (1 if even[i] else -1) > 0
               for i,t in enumerate(parameters))


def main():
    check_file(2, 7, 11, TWELVE)
    order = cyclic_order(TWELVE)
    print("Counterclockwise from +x. Residues are least nonnegative.")
    print("id   t   x   y   mod 7   mod 11")
    for i in order:
        t = TWELVE[i]
        x, y, z = point(t)
        print(i, t, Fraction(x,z), Fraction(y,z), reduce_at(t,7), reduce_at(t,11))
    for primes in [(7,), (11,), (7,11)]:
        masks = working_masks(12, collisions(TWELVE, primes))
        degree = min(price(marking(m,12), order) for m in masks)
        print("/".join(map(str, primes)), "markings", len(masks), "minimum degree", degree)
    assert all(quartic(t) * (-1)**i > 0 for i,t in enumerate(TWELVE))
    print("Quartic positive exactly on 0, 2, 4, 6, 8, 10.")
    assert not working_masks(12, collisions(TWELVE, [7,11], tagged=False))
    print("Without the prime tag: no marking separates 0, 1, 2.")
    for k in (1,2,3,5,10):
        p, q, ts = family(k)
        check_file(k, p, q, ts)
        print(f"k={k}: {6*k} points, primes {p} and {q}, "
              f"{4*k} changes, {2*k} checked line factors")


    for k in (1,2,3,5,10):
        p, q, ts = family(k, EIGHT)
        check_file(k, p, q, ts, EIGHT)
        print(f"k={k}: {8*k} points, primes {p} and {q}, "
              f"{8*k} changes, {4*k} checked line factors")


if __name__ == "__main__":
    main()
